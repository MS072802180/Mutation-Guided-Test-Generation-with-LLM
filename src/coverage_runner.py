"""
Line and branch coverage of a test suite (standard library only).

The target is instrumented with the ast module:
  * every statement inside a function body records its line when it runs;
  * every `if` / `while` / conditional-expression test records whether it
    evaluated True and/or False (branch coverage = outcomes seen / 2 x tests).
The instrumented copy is run with pytest in a temporary folder, exactly like a
mutant, so the original file is never touched.

Coverage is recorded for every mode at every iteration, and is the feedback
signal of the coverage-guided mode (the coverage-vs-mutation comparison).
"""
from __future__ import annotations

import ast
import json
import shutil
import tempfile
from dataclasses import dataclass, field
from pathlib import Path

from src.mutation_runner import run_pytest

HEADER = '''
import atexit as _cv_atexit, json as _cv_json, os as _cv_os
_cv_lines = set()
_cv_br = {}
def _cv_save():
    p = _cv_os.environ.get("CV_OUT")
    if p:
        with open(p, "w") as fh:
            _cv_json.dump({"lines": sorted(_cv_lines), "branches": {str(k): v for k, v in _cv_br.items()}}, fh)
_cv_atexit.register(_cv_save)
def _cv_l(n):
    _cv_lines.add(n)
def _cv_b(i, value):
    seen = _cv_br.setdefault(i, [False, False])
    seen[0 if value else 1] = True
    return value
'''


@dataclass
class CoverageReport:
    line_coverage: float
    branch_coverage: float
    lines_total: int
    branches_total: int
    uncovered_lines: list[dict] = field(default_factory=list)      # {"line", "code"}
    missing_branches: list[dict] = field(default_factory=list)     # {"line", "condition", "missing"}

    def as_dict(self) -> dict:
        return {"line_coverage": round(self.line_coverage, 4), "branch_coverage": round(self.branch_coverage, 4),
                "lines_total": self.lines_total, "branches_total": self.branches_total,
                "uncovered_lines": self.uncovered_lines, "missing_branches": self.missing_branches}


class _Instrument(ast.NodeTransformer):
    def __init__(self):
        self.lines: list[int] = []
        self.branches: list[tuple[int, int, str]] = []       # (id, line, condition text)
        self.depth = 0

    def _wrap_test(self, node):
        bid = len(self.branches)
        self.branches.append((bid, node.test.lineno, ast.unparse(node.test)))
        node.test = ast.Call(func=ast.Name("_cv_b", ast.Load()),
                             args=[ast.Constant(bid), node.test], keywords=[])

    def _body(self, body):
        new = []
        for i, stmt in enumerate(body):
            is_doc = (i == 0 and isinstance(stmt, ast.Expr) and isinstance(stmt.value, ast.Constant)
                      and isinstance(stmt.value.value, str))
            if self.depth > 0 and not is_doc:
                self.lines.append(stmt.lineno)
                new.append(ast.Expr(ast.Call(func=ast.Name("_cv_l", ast.Load()),
                                             args=[ast.Constant(stmt.lineno)], keywords=[])))
            new.append(self.visit(stmt))
        return new

    def visit_FunctionDef(self, node):
        self.depth += 1
        node.body = self._body(node.body)
        self.depth -= 1
        return node

    visit_AsyncFunctionDef = visit_FunctionDef

    def generic_visit(self, node):
        for name in ("body", "orelse", "finalbody"):
            value = getattr(node, name, None)
            if isinstance(value, list) and value and isinstance(value[0], ast.stmt) \
                    and not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                setattr(node, name, self._body(value))
        if isinstance(node, ast.Try):
            for h in node.handlers:
                h.body = self._body(h.body)
        for field_name, value in ast.iter_fields(node):
            if field_name in ("body", "orelse", "finalbody", "handlers"):
                continue
            if isinstance(value, ast.AST):
                setattr(node, field_name, self.visit(value))
            elif isinstance(value, list):
                setattr(node, field_name, [self.visit(v) if isinstance(v, ast.AST) else v for v in value])
        return node

    def visit_If(self, node):
        node = self.generic_visit(node)
        if self.depth > 0:
            self._wrap_test(node)
        return node

    visit_While = visit_If

    def visit_IfExp(self, node):
        node = self.generic_visit(node)
        if self.depth > 0:
            self._wrap_test(node)
        return node


def instrument(source: str):
    tree = ast.parse(source)
    inst = _Instrument()
    tree = inst.visit(tree)
    body = tree.body
    pos = 1 if body and isinstance(body[0], ast.Expr) and isinstance(getattr(body[0], "value", None), ast.Constant) else 0
    while pos < len(body) and isinstance(body[pos], ast.ImportFrom) and body[pos].module == "__future__":
        pos += 1
    tree.body[pos:pos] = ast.parse(HEADER).body
    ast.fix_missing_locations(tree)
    return ast.unparse(tree), sorted(set(inst.lines)), inst.branches


def measure_coverage(target_path: Path, test_source: str | None) -> CoverageReport:
    target_path = Path(target_path)
    source = target_path.read_text(encoding="utf-8")
    src_lines = source.splitlines()
    inst_src, lines, branches = instrument(source)
    covered, br = set(), {}
    if test_source and test_source.strip():
        out = Path(tempfile.mkdtemp(prefix="mgcov_")) / "cov.json"
        try:
            rc, _, _ = run_pytest(target_path.stem, inst_src, test_source, timeout=120,
                                  env_extra={"CV_OUT": str(out)})
            if out.exists():
                data = json.loads(out.read_text())
                covered = set(data["lines"])
                br = {int(k): v for k, v in data["branches"].items()}
        finally:
            shutil.rmtree(out.parent, ignore_errors=True)
    uncovered = [{"line": n, "code": src_lines[n - 1].strip()} for n in lines if n not in covered]
    missing, seen_outcomes = [], 0
    for bid, line, cond in branches:
        t, f = br.get(bid, [False, False])
        seen_outcomes += int(t) + int(f)
        if not (t and f):
            what = "never evaluated" if not (t or f) else ("never True" if not t else "never False")
            missing.append({"line": line, "condition": cond, "missing": what})
    return CoverageReport(
        line_coverage=(len(lines) - len(uncovered)) / len(lines) if lines else 1.0,
        branch_coverage=seen_outcomes / (2 * len(branches)) if branches else 1.0,
        lines_total=len(lines), branches_total=len(branches),
        uncovered_lines=uncovered, missing_branches=missing)
