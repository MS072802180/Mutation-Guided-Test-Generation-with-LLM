"""
Rule-based mutant generator (standard library only).

Replaces MutPy, which is unmaintained (last release 2019) and does not run on
current Python versions. The operator set follows MutPy's naming:

    AOR  arithmetic operator replacement      a + b   ->  a - b
    ROR  relational operator replacement      a < b   ->  a <= b
    LCR  logical connector replacement        a and b ->  a or b
    COI  conditional operator insertion       if c:   ->  if not c:
    UOD  unary operator deletion              -x      ->  x
    CRP  constant replacement                 5 -> 6, True -> False, "s" -> ""
    ASR  augmented assignment replacement     x += 1  ->  x -= 1
    SDL  statement deletion                   x = f() ->  pass
    RVR  return value replacement             return e -> return None

Every mutant is described as "replace node X with node X'". The same
description is used twice:
  1. to build the mutant module (X replaced by X'), and
  2. to build an *instrumented* module, where X is replaced by a probe that
     records whether the location was reached and whether X and X' produced
     different values (infection). This powers the root-cause diagnosis of
     surviving mutants (reach / infect / propagate).
"""
from __future__ import annotations

import ast
import copy
import types
from dataclasses import dataclass, field

# --------------------------------------------------------------------------
# Operator tables
# --------------------------------------------------------------------------
AOR = {
    ast.Add: [ast.Sub], ast.Sub: [ast.Add], ast.Mult: [ast.Div],
    ast.Div: [ast.Mult], ast.FloorDiv: [ast.Div], ast.Mod: [ast.FloorDiv],
    ast.Pow: [ast.Mult],
}
ROR = {
    ast.Lt: [ast.LtE, ast.Gt], ast.LtE: [ast.Lt, ast.GtE],
    ast.Gt: [ast.GtE, ast.Lt], ast.GtE: [ast.Gt, ast.LtE],
    ast.Eq: [ast.NotEq], ast.NotEq: [ast.Eq],
    ast.Is: [ast.IsNot], ast.IsNot: [ast.Is],
    ast.In: [ast.NotIn], ast.NotIn: [ast.In],
}
ASR = {ast.Add: ast.Sub, ast.Sub: ast.Add, ast.Mult: ast.Div, ast.Div: ast.Mult}

# Expression types whose double evaluation could repeat side effects. If the
# mutated expression contains one of these, the probe records reach only.
_UNSAFE = (ast.Call, ast.Await, ast.Yield, ast.YieldFrom, ast.NamedExpr)


@dataclass
class Mutant:
    id: int
    operator: str
    lineno: int
    description: str          # e.g. "a + b <= c  ->  a + b < c"
    original_line: str        # full source line from the target
    source: str = field(repr=False)        # full mutated module source
    probe_source: str = field(repr=False)  # instrumented module source
    infection_measurable: bool = True

    def as_dict(self) -> dict:
        return {
            "id": self.id, "operator": self.operator, "line": self.lineno,
            "description": self.description,
            "original_line": self.original_line.strip(),
        }


# --------------------------------------------------------------------------
# Helpers
# --------------------------------------------------------------------------
def _parents(tree: ast.AST) -> dict:
    parents = {}
    for node in ast.walk(tree):
        for child in ast.iter_child_nodes(node):
            parents[child] = node
    return parents


def _replace(parents: dict, old: ast.AST, new) -> None:
    """Replace `old` in its parent with `new` (a node or list of stmts)."""
    parent = parents[old]
    for name, value in ast.iter_fields(parent):
        if isinstance(value, list):
            for i, item in enumerate(value):
                if item is old:
                    if isinstance(new, list):
                        value[i:i + 1] = new
                    else:
                        value[i] = new
                    return
        elif value is old:
            setattr(parent, name, new)
            return
    raise ValueError("node not found in parent")


def _excluded_ids(tree: ast.AST) -> set:
    """Nodes that must never be mutated: docstrings, annotations, f-strings,
    and anything under `if __name__ == "__main__":`."""
    skip = set()

    def mark(n):
        for sub in ast.walk(n):
            skip.add(id(sub))

    for node in ast.walk(tree):
        body = getattr(node, "body", None)
        if isinstance(node, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) \
                and body and isinstance(body[0], ast.Expr) \
                and isinstance(body[0].value, ast.Constant) and isinstance(body[0].value.value, str):
            mark(body[0])
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            if node.returns:
                mark(node.returns)
            for a in node.args.args + node.args.kwonlyargs + node.args.posonlyargs:
                if a.annotation:
                    mark(a.annotation)
        if isinstance(node, ast.AnnAssign):
            mark(node.annotation)
        if isinstance(node, ast.JoinedStr):
            mark(node)
        if isinstance(node, ast.If) and "__name__" in ast.unparse(node.test):
            mark(node)
    return skip


def _const_alternative(value):
    if isinstance(value, bool):
        return [not value]
    if isinstance(value, (int, float)):
        return [value + 1]
    if isinstance(value, str):
        return [""] if value else ["XX"]
    return []


# --------------------------------------------------------------------------
# Mutation-site discovery
# --------------------------------------------------------------------------
def _sites(tree: ast.AST):
    """Yield (node_index, operator, kind, alt) for every mutation site.

    kind == "expr": replace an expression (focus) with a new expression.
    kind == "stmt": replace a statement with a new statement.
    Node indices refer to the order of ast.walk on a fresh parse, which is
    deterministic, so a site can be re-located in a new copy of the tree.
    """
    skip = _excluded_ids(tree)
    for idx, node in enumerate(ast.walk(tree)):
        if id(node) in skip:
            continue
        if isinstance(node, ast.BinOp) and type(node.op) in AOR:
            for alt in AOR[type(node.op)]:
                yield idx, "AOR", "expr", alt
        elif isinstance(node, ast.Compare):
            for pos, op in enumerate(node.ops):
                for alt in ROR.get(type(op), []):
                    yield idx, "ROR", "expr", (pos, alt)
        elif isinstance(node, ast.BoolOp):
            yield idx, "LCR", "expr", None
        elif isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.Not)):
            yield idx, "UOD", "expr", None
        elif isinstance(node, ast.Constant):
            for alt in _const_alternative(node.value):
                yield idx, "CRP", "expr", alt
        elif isinstance(node, (ast.If, ast.While)):
            yield idx, "COI", "expr", None
        elif isinstance(node, ast.Return) and node.value is not None and not (
                isinstance(node.value, ast.Constant) and node.value.value is None):
            yield idx, "RVR", "expr", None
        if isinstance(node, ast.AugAssign) and type(node.op) in ASR:
            yield idx, "ASR", "stmt", None
        if isinstance(node, (ast.Assign, ast.AugAssign, ast.AnnAssign, ast.Expr, ast.Raise)):
            if isinstance(node, ast.AnnAssign) and node.value is None:
                continue
            yield idx, "SDL", "stmt", None


def _focus_and_replacement(node, operator, alt):
    """Return (focus_node, new_node) for a site, without modifying `node`."""
    if operator == "AOR":
        new = copy.deepcopy(node); new.op = alt(); return node, new
    if operator == "ROR":
        pos, op = alt
        new = copy.deepcopy(node); new.ops[pos] = op(); return node, new
    if operator == "LCR":
        new = copy.deepcopy(node)
        new.op = ast.Or() if isinstance(node.op, ast.And) else ast.And()
        return node, new
    if operator == "UOD":
        return node, copy.deepcopy(node.operand)
    if operator == "CRP":
        return node, ast.Constant(value=alt)
    if operator == "COI":
        return node.test, ast.UnaryOp(op=ast.Not(), operand=copy.deepcopy(node.test))
    if operator == "RVR":
        return node.value, ast.Constant(value=None)
    if operator == "ASR":
        new = copy.deepcopy(node); new.op = ASR[type(node.op)](); return node, new
    if operator == "SDL":
        return node, ast.Pass()
    raise ValueError(operator)


# --------------------------------------------------------------------------
# Probe (instrumentation) code injected into the module under analysis
# --------------------------------------------------------------------------
PROBE_HEADER = '''
import atexit as _mg_atexit, json as _mg_json, os as _mg_os
_mg_state = {"reached": False, "infected": False, "compared": False}
def _mg_save():
    p = _mg_os.environ.get("MG_PROBE_OUT")
    if p:
        with open(p, "w") as fh:
            _mg_json.dump(_mg_state, fh)
_mg_atexit.register(_mg_save)
def _mg_reach():
    _mg_state["reached"] = True
def _mg_reach_expr(mut):
    _mg_state["reached"] = True
    return mut()
def _mg_probe(orig, mut):
    _mg_state["reached"] = True
    try:
        o, oe = orig(), None
    except Exception as e:
        o, oe = None, e
    try:
        m, me = mut(), None
    except Exception as e:
        m, me = None, e
    _mg_state["compared"] = True
    if (oe is None) != (me is None) or (oe is not None and type(oe) is not type(me)):
        _mg_state["infected"] = True
    elif oe is None:
        try:
            if type(o) is not type(m) or bool(o != m):
                _mg_state["infected"] = True
        except Exception:
            _mg_state["infected"] = True
    if me is not None:
        raise me
    return m
'''


def _insert_header(tree: ast.Module, header: str) -> None:
    pos = 0
    body = tree.body
    if body and isinstance(body[0], ast.Expr) and isinstance(getattr(body[0], "value", None), ast.Constant) \
            and isinstance(body[0].value.value, str):
        pos = 1
    while pos < len(body) and isinstance(body[pos], ast.ImportFrom) and body[pos].module == "__future__":
        pos += 1
    tree.body[pos:pos] = ast.parse(header).body


def _lambda(expr):
    return ast.Lambda(
        args=ast.arguments(posonlyargs=[], args=[], vararg=None, kwonlyargs=[],
                           kw_defaults=[], kwarg=None, defaults=[]),
        body=expr)


def _call(name, *args):
    return ast.Call(func=ast.Name(id=name, ctx=ast.Load()), args=list(args), keywords=[])


def _bytecode_signature(code: types.CodeType):
    """Compiled form of a module, used for Trivial Compiler Equivalence (TCE):
    a mutant that compiles to the same bytecode as the original (or as another
    mutant) is equivalent (or a duplicate) and is discarded."""
    parts = [code.co_code, tuple(code.co_names)]
    for c in code.co_consts:
        parts.append(_bytecode_signature(c) if isinstance(c, types.CodeType) else repr(c))
    return tuple(parts)


# --------------------------------------------------------------------------
# Public API
# --------------------------------------------------------------------------
TCE_STATS = {"equivalent": 0, "duplicate": 0}   # discarded by the last call


def generate_mutants(source: str) -> list[Mutant]:
    base_tree = ast.parse(source)
    original_unparsed = ast.unparse(base_tree)
    lines = source.splitlines()
    seen = {original_unparsed}
    original_sig = _bytecode_signature(compile(original_unparsed, "<orig>", "exec"))
    seen_sigs = set()
    TCE_STATS.update(equivalent=0, duplicate=0)
    mutants: list[Mutant] = []

    for idx, operator, kind, alt in list(_sites(base_tree)):
        # --- mutant module ---
        tree = ast.parse(source)
        node = list(ast.walk(tree))[idx]
        parents = _parents(tree)
        focus, new = _focus_and_replacement(node, operator, alt)
        before, after = ast.unparse(focus), ast.unparse(new)
        lineno = getattr(focus, "lineno", None) or getattr(node, "lineno", 0)
        _replace(parents, focus, new)
        ast.fix_missing_locations(tree)
        try:
            mutated_src = ast.unparse(tree)
            code = compile(mutated_src, "<mutant>", "exec")
        except (SyntaxError, ValueError):
            continue
        if mutated_src in seen:          # identical to original or a duplicate
            continue
        seen.add(mutated_src)
        sig = _bytecode_signature(code)
        if sig == original_sig:          # TCE: equivalent mutant
            TCE_STATS["equivalent"] += 1
            continue
        if sig in seen_sigs:             # TCE: duplicate of an earlier mutant
            TCE_STATS["duplicate"] += 1
            continue
        seen_sigs.add(sig)

        # --- instrumented module (same site, probe instead of mutation) ---
        ptree = ast.parse(source)
        pnode = list(ast.walk(ptree))[idx]
        pparents = _parents(ptree)
        pfocus, pnew = _focus_and_replacement(pnode, operator, alt)
        if operator == "CRP" and isinstance(pparents.get(pfocus), ast.expr):
            # A replaced constant always "differs" from itself; measure
            # infection on the enclosing expression instead (a <= 0 vs a <= 1).
            parent = pparents[pfocus]
            _replace(pparents, pfocus, pnew)
            mutated_parent = copy.deepcopy(parent)
            _replace({pnew: parent}, pnew, pfocus)
            pfocus, pnew = parent, mutated_parent
        measurable = True
        if kind == "expr":
            unsafe = any(isinstance(n, _UNSAFE) for n in ast.walk(pfocus))
            if unsafe:
                measurable = False
                probe = _call("_mg_reach_expr", _lambda(pnew))
            else:
                probe = _call("_mg_probe", _lambda(copy.deepcopy(pfocus)), _lambda(pnew))
            _replace(pparents, pfocus, probe)
        else:
            measurable = False
            _replace(pparents, pfocus, [ast.Expr(value=_call("_mg_reach")), pnew])
        _insert_header(ptree, PROBE_HEADER)
        ast.fix_missing_locations(ptree)
        try:
            probe_src = ast.unparse(ptree)
            compile(probe_src, "<probe>", "exec")
        except (SyntaxError, ValueError):
            probe_src, measurable = "", False

        if kind == "stmt" and operator == "SDL":
            description = f"delete statement `{before.splitlines()[0]}`"
        else:
            description = f"`{before}`  ->  `{after}`"
        mutants.append(Mutant(
            id=len(mutants) + 1, operator=operator, lineno=lineno,
            description=description,
            original_line=lines[lineno - 1] if 0 < lineno <= len(lines) else "",
            source=mutated_src, probe_source=probe_src,
            infection_measurable=measurable,
        ))
    return mutants
