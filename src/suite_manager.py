"""
Turns raw LLM output into a clean, passing pytest suite.

Problems in an earlier version of this code that this module fixes:
  * Tests that FAIL on the original code were kept. A failing test "kills"
    every mutant, so the mutation score was meaningless. Such tests are now
    removed (and counted: they are wrong oracles, see the survey's Gap 5).
  * New tests were appended as raw text, so a re-used name like `test_valid`
    silently replaced the earlier test. Names are now made unique.
  * Syntax errors or bad imports in one iteration broke the whole suite.
    A broken chunk is now rejected and the previous suite is kept.
"""
from __future__ import annotations

import ast
import re
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from pathlib import Path

from src.mutation_runner import run_pytest


@dataclass
class MergeResult:
    source: str                      # the resulting suite (always passes on original)
    accepted: bool                   # was any new code accepted?
    added_tests: int = 0
    removed_failing: list[str] = field(default_factory=list)
    rejected_reason: str = ""


def extract_code(raw: str) -> str:
    """Pull Python code out of an LLM reply (handles ``` fences)."""
    blocks = re.findall(r"```(?:python|py)?[ \t]*\n(.*?)```", raw, re.DOTALL)
    code = "\n\n".join(b.strip() for b in blocks) if blocks else raw.strip()
    return code.strip().strip("`")


def fix_imports(code: str, module_name: str) -> str:
    """LLMs often write `from targets.triangle import ...`; tests run with the
    module importable directly, so rewrite that to `from triangle import ...`."""
    code = re.sub(rf"from\s+[\w.]*\.{module_name}\s+import", f"from {module_name} import", code)
    code = re.sub(rf"import\s+[\w.]*\.{module_name}\s+as", f"import {module_name} as", code)
    return _drop_builtin_imports(code, module_name)


def _drop_builtin_imports(code: str, module_name: str) -> str:
    """Some models write `from target import Foo, ValueError`. Built-ins are not
    defined in the target, so the import fails and the whole file is rejected.
    Built-in names are always available, so drop them from the import list."""
    import builtins
    pat = re.compile(rf"^([ \t]*)from\s+{module_name}\s+import\s+\(?([^()\n]+?)\)?[ \t]*$", re.M)

    def repl(m):
        keep = [n.strip() for n in m.group(2).split(",") if n.strip()
                and not hasattr(builtins, n.strip().split(" as ")[0].strip())]
        return f"{m.group(1)}from {module_name} import {', '.join(keep)}" if keep else ""
    return pat.sub(repl, code)


def count_tests(source: str) -> int:
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return 0
    n = 0
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name.startswith("test"):
            n += 1
        elif isinstance(node, ast.ClassDef) and node.name.startswith("Test"):
            n += sum(1 for b in node.body
                     if isinstance(b, (ast.FunctionDef, ast.AsyncFunctionDef)) and b.name.startswith("test"))
    return n


def _defined_names(tree: ast.Module) -> dict:
    names = {}
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            names[node.name] = ast.unparse(node)
        elif isinstance(node, ast.Assign):
            for t in node.targets:
                if isinstance(t, ast.Name):
                    names[t.id] = ast.unparse(node)
    return names


class _Renamer(ast.NodeTransformer):
    def __init__(self, mapping):
        self.mapping = mapping

    def visit_Name(self, node):
        if node.id in self.mapping:
            node.id = self.mapping[node.id]
        return node

    def _def(self, node):
        if node.name in self.mapping:
            node.name = self.mapping[node.name]
        self.generic_visit(node)
        return node

    visit_FunctionDef = visit_AsyncFunctionDef = visit_ClassDef = _def


def _merge_sources(existing: str, new: str, tag: str) -> str:
    old_tree = ast.parse(existing) if existing.strip() else ast.Module(body=[], type_ignores=[])
    new_tree = ast.parse(new)
    old_names = _defined_names(old_tree)
    new_names = _defined_names(new_tree)

    mapping, drop = {}, set()
    for name, src in new_names.items():
        if name in old_names:
            if old_names[name] == src:
                drop.add(name)                 # identical definition: skip
            else:
                mapping[name] = f"{name}_{tag}"
    new_tree = _Renamer(mapping).visit(new_tree)

    imports, seen_imports, body = [], set(), []
    for node in old_tree.body + new_tree.body:
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            key = ast.unparse(node)
            if key not in seen_imports:
                seen_imports.add(key)
                imports.append(node)
        else:
            body.append(node)
    old_ids = {id(n) for n in old_tree.body}
    body = [n for n in body if id(n) in old_ids or getattr(n, "name", None) not in drop]
    module = ast.Module(body=imports + body, type_ignores=[])
    return ast.unparse(ast.fix_missing_locations(module)) + "\n"


def _failing_tests(junit_xml: str) -> list[tuple[str | None, str]]:
    """Return (class_name or None, function_name) for each failing test."""
    failing = []
    root = ET.fromstring(junit_xml)
    for case in root.iter("testcase"):
        if case.find("failure") is None and case.find("error") is None:
            continue
        name = case.get("name", "").split("[")[0]
        classname = case.get("classname", "")
        parts = classname.split(".")
        cls = parts[-1] if len(parts) > 1 and parts[-1].startswith("Test") else None
        failing.append((cls, name))
    return failing


def _remove_tests(source: str, failing: list[tuple[str | None, str]]) -> str:
    tree = ast.parse(source)
    top = {n for c, n in failing if c is None}
    by_class = {}
    for c, n in failing:
        if c:
            by_class.setdefault(c, set()).add(n)
    new_body = []
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name in top:
            continue
        if isinstance(node, ast.ClassDef) and node.name in by_class:
            node.body = [b for b in node.body
                         if not (isinstance(b, (ast.FunctionDef, ast.AsyncFunctionDef))
                                 and b.name in by_class[node.name])]
            if not any(isinstance(b, (ast.FunctionDef, ast.AsyncFunctionDef)) for b in node.body):
                continue
        new_body.append(node)
    tree.body = new_body
    return ast.unparse(tree) + "\n"


def merge_and_validate(target_path: Path, existing_suite: str, llm_reply: str, tag: str) -> MergeResult:
    """Merge new LLM tests into the suite, keeping only tests that pass on the
    ORIGINAL code. The original implementation is treated as the oracle,
    which is exactly the assumption the survey's Gap 5 criticizes."""
    target_path = Path(target_path)
    module_name = target_path.stem
    module_source = target_path.read_text(encoding="utf-8")

    code = fix_imports(extract_code(llm_reply), module_name)
    try:
        ast.parse(code)
    except SyntaxError as e:
        return MergeResult(existing_suite, False, rejected_reason=f"syntax error: {e}")
    if count_tests(code) == 0:
        return MergeResult(existing_suite, False, rejected_reason="no test functions found")

    candidate = _merge_sources(existing_suite, code, tag)
    removed: list[str] = []
    for _ in range(3):
        rc, output, xml = run_pytest(module_name, module_source, candidate, timeout=120, junit=True)
        if rc == 0:
            added = count_tests(candidate) - count_tests(existing_suite)
            return MergeResult(candidate, added > 0, max(added, 0), removed)
        if rc == "timeout":
            return MergeResult(existing_suite, False, rejected_reason="suite timed out on original code")
        if rc != 1 or not xml:
            tail = output.strip().splitlines()[-5:]
            return MergeResult(existing_suite, False,
                               rejected_reason="collection/import error: " + " | ".join(tail))
        failing = _failing_tests(xml)
        if not failing:
            break
        removed += [f"{c + '::' if c else ''}{n}" for c, n in failing]
        candidate = _remove_tests(candidate, failing)
        if count_tests(candidate) == 0:
            return MergeResult(existing_suite, False, removed_failing=removed,
                               rejected_reason="every new test failed on the original code")
    return MergeResult(existing_suite, False, removed_failing=removed,
                       rejected_reason="could not obtain a passing suite")
