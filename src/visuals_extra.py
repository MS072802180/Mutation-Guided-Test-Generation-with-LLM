"""
Additional visuals for the paper and the presentation.

Result figures (need a finished run)
  fig10_forest            every paired comparison: mean difference with 95% CI, by target set
  fig11_wrong_oracles     generated tests that failed on the original code, by mode (Gap 5)
Method figures (explain the approach; drawn from the code's real settings)
  method_pipeline         generate -> validate -> mutate -> diagnose -> feed back
  method_diagnosis        reach / infect / detect decision for a surviving mutant
  method_design           experimental design: targets x repeats x modes, shared iteration 0
Tables (LaTeX tabulars)
  benchmark_table.tex     the target programs: size, mutants
  operators_def_table.tex mutation operators with an example of each
  design_table.tex        experimental settings of the run
  example_feedback.tex    a real mutation-feedback excerpt from the run (verbatim)
"""
from __future__ import annotations

import ast
import json
import random
from collections import Counter
from pathlib import Path
from statistics import mean

import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

from src.analysis import COMPARISONS, MODES, job_files
from src.mutator import generate_mutants
from src.prompt_templates import format_survivors, pick_survivors

BLUE, ORANGE, AQUA, YELLOW, MAGENTA, VIOLET = "#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4", "#6250d6"
GRAY, INK, INK2, GRID = "#8a8985", "#0b0b0b", "#52514e", "#e4e3de"
MODE_COLOR = {"mutation": BLUE, "coverage": AQUA, "blind": ORANGE}
OPERATOR_INFO = [
    ("AOR", "Arithmetic operator replacement", "a + b", "a - b"),
    ("ROR", "Relational operator replacement", "a < b", "a <= b"),
    ("LCR", "Logical connector replacement", "a and b", "a or b"),
    ("COI", "Conditional operator insertion", "if c:", "if not c:"),
    ("UOD", "Unary operator deletion", "-x", "x"),
    ("CRP", "Constant replacement", '5, True, "s"', '6, False, ""'),
    ("ASR", "Augmented assignment replacement", "x += 1", "x -= 1"),
    ("SDL", "Statement deletion", "x = f()", "pass"),
    ("RVR", "Return value replacement", "return e", "return None"),
]


def _size(single: float, double: float, wide: bool) -> float:
    return double if wide else single


# --------------------------------------------------------------------------
# Result figures
# --------------------------------------------------------------------------
def fig_forest(comps: list[dict], single: float, double: float):
    sets = [s for s in ("all", "hand-written", "headroom") if any(c["subset"] == s for c in comps)]
    ids = [cid for cid, *_ in COMPARISONS if cid in {c["id"] for c in comps if c["subset"] in sets}]
    if not sets or not ids:
        return None
    label = {cid: lbl.replace(" (iteration 0)", "").replace("HumanEval human-written tests", "human tests")
             for cid, lbl, *_ in COMPARISONS}
    fig, axes = plt.subplots(1, len(sets), figsize=(double, 0.32 * len(ids) + 1.0), sharey=True, squeeze=False)
    for ax, sname in zip(axes[0], sets):
        for y, cid in enumerate(ids):
            c = next((x for x in comps if x["subset"] == sname and x["id"] == cid), None)
            if not c:
                continue
            sig = c["p_holm"] < 0.05
            color = BLUE if c["mean_diff"] > 0 else ORANGE if c["mean_diff"] < 0 else GRAY
            ax.plot([c["ci95_low"] * 100, c["ci95_high"] * 100], [y, y], color=color, lw=1.6, zorder=2)
            ax.scatter([c["mean_diff"] * 100], [y], s=30, zorder=3, color=color if sig else "white",
                       edgecolor=color, lw=1.4)
        ax.axvline(0, color=GRAY, lw=0.8, zorder=1)
        ax.set_title(f"{sname} (n = {max((c['n_targets'] for c in comps if c['subset'] == sname), default=0)})",
                     color=INK)
        ax.set_xlabel("Mean difference (pts), 95% CI")
        ax.grid(axis="y", visible=False)
    axes[0][0].set_yticks(range(len(ids)), [f"{cid}: {label[cid]}" for cid in ids])
    axes[0][0].invert_yaxis()
    fig.text(0.99, 0.01, "filled = significant after Holm correction (p < 0.05)", ha="right", fontsize=6.5,
             color=INK2)
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    return fig


def fig_wrong_oracles(results: list[dict], single: float, double: float):
    modes = [m for m in MODES if any(r["mode"] == m for r in results)]
    fig, ax = plt.subplots(figsize=(single, 2.2))
    rng = random.Random(565)
    for i, m in enumerate(modes):
        # per target: removed tests in feedback rounds, averaged over repeats
        per_t = {}
        for r in results:
            if r["mode"] == m:
                fb = sum(h["tests_removed_failing_on_original"] for h in r["history"][1:])
                per_t.setdefault(r["target"], []).append(fb)
        vals = [mean(v) for v in per_t.values()]
        if not vals:
            continue
        mu = mean(vals)
        boots = sorted(mean(rng.choice(vals) for _ in vals) for _ in range(2000))
        ax.bar(i, mu, color=MODE_COLOR[m], width=0.6, zorder=3)
        ax.errorbar(i, mu, yerr=[[mu - boots[50]], [boots[1949] - mu]], color=INK2, capsize=3, lw=0.9, zorder=4)
        ax.text(i, boots[1949] + 0.03, f"{mu:.2f}", ha="center", va="bottom", fontsize=7, color=INK2)
    ax.set_xticks(range(len(modes)), [f"{m.capitalize()}\nfeedback" for m in modes])
    ax.set_ylabel("Wrong-oracle tests per target\n(feedback rounds, mean, 95% CI)")
    ax.grid(axis="x", visible=False)
    fig.tight_layout()
    return fig


# --------------------------------------------------------------------------
# Method diagrams
# --------------------------------------------------------------------------
def _box(ax, x, y, w, h, text, color, fs=7.5, bold=False):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.02,rounding_size=0.08",
                                facecolor=color + "22", edgecolor=color, lw=1.2))
    ax.text(x, y, text, ha="center", va="center", fontsize=fs, color=INK, weight="bold" if bold else "normal",
            wrap=True)


def _arrow(ax, a, b, text="", color=INK2, rad=0.0, fs=None):
    fs = fs or max(6.5, plt.rcParams["font.size"] * 0.8)
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=9, color=color, lw=1.1,
                                 connectionstyle=f"arc3,rad={rad}"))
    if text:
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        if abs(a[0] - b[0]) < 0.05:          # vertical arrow: label to the right
            ax.text(mx + 0.1, my, text, ha="left", va="center", fontsize=fs, color=INK2)
        else:
            ax.text(mx, my + 0.08, text, ha="center", va="bottom", fontsize=fs, color=INK2)


def method_pipeline(single: float, double: float, fs: float = 7.5):
    fig, ax = plt.subplots(figsize=(double, double * 0.32))
    ax.set_xlim(0, 10)
    ax.set_ylim(0.2, 2.6)
    ax.axis("off")
    xs = [1.0, 3.0, 5.0, 7.0, 9.0]
    labels = [("Target program\n+ docstring", GRAY), ("LLM writes\npytest tests", VIOLET),
              ("Validate on original\n(drop failing tests)", YELLOW), ("Mutation analysis\n(9 operators)", BLUE),
              ("Diagnose survivors\nreach / infect / detect", AQUA)]
    for x, (t, c) in zip(xs, labels):
        _box(ax, x, 2.0, 1.75, 0.85, t, c, fs=fs)
    for x1, x2 in zip(xs, xs[1:]):
        _arrow(ax, (x1 + 0.9, 2.0), (x2 - 0.9, 2.0))
    _arrow(ax, (9.0, 1.55), (3.0, 1.55), "", color=BLUE, rad=-0.22)
    ax.text(6.0, 0.7, "Feedback prompt: surviving mutants + why each survived  (up to 4 rounds)",
            ha="center", fontsize=fs - 0.5, color=BLUE)
    ax.text(6.0, 0.36, "Control arms use the same loop with uncovered lines (coverage) or no signal (blind)",
            ha="center", fontsize=fs - 1.5, color=INK2, style="italic")
    fig.tight_layout()
    return fig


def method_diagnosis(single: float, double: float, fs: float = 7.5):
    fig, ax = plt.subplots(figsize=(double, double * 0.33))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 3.3)
    ax.axis("off")
    _box(ax, 1.0, 2.6, 1.7, 0.7, "Surviving\nmutant", GRAY, fs, bold=True)
    _box(ax, 3.6, 2.6, 2.0, 0.7, "Does any test execute\nthe mutated line?", VIOLET, fs)
    _box(ax, 6.6, 2.6, 2.2, 0.7, "Does any test input make\noriginal and mutant differ?", VIOLET, fs)
    _box(ax, 3.6, 0.8, 2.0, 0.75, "NOT REACHED\nadd inputs that reach it", BLUE, fs)
    _box(ax, 6.6, 0.8, 2.2, 0.75, "REACHED, NOT INFECTED\nmissing boundary value\n(or equivalent mutant)", ORANGE, fs - 0.5)
    _box(ax, 9.0, 0.8, 1.9, 0.75, "INFECTED, NOT\nDETECTED\nweak assertion", AQUA, fs - 0.5)
    _arrow(ax, (1.85, 2.6), (2.6, 2.6))
    _arrow(ax, (4.6, 2.6), (5.5, 2.6), "yes")
    _arrow(ax, (3.6, 2.25), (3.6, 1.18), "no")
    _arrow(ax, (6.6, 2.25), (6.6, 1.18), "no")
    _arrow(ax, (7.7, 2.6), (9.0, 1.18), "yes", rad=-0.2)
    ax.text(5.0, 3.15, "Measured automatically: the mutated expression is instrumented to record reach and infection",
            ha="center", fontsize=fs - 1, color=INK2, style="italic")
    fig.tight_layout()
    return fig


def method_design(config: dict, n_targets: dict, single: float, double: float, fs: float = 7.5):
    fig, ax = plt.subplots(figsize=(double, double * 0.30))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 3)
    ax.axis("off")
    tgt = f"{n_targets.get('custom', 0)} hand-written\n+ {n_targets.get('humaneval', 0)} HumanEval programs"
    _box(ax, 1.1, 1.5, 1.9, 1.0, tgt, GRAY, fs)
    _box(ax, 3.3, 1.5, 1.7, 1.0, f"x {config.get('repeats', 1)} independent\nrepeats", VIOLET, fs)
    _box(ax, 5.4, 1.5, 1.7, 1.0, "Iteration 0\nvanilla prompt\n(shared)", YELLOW, fs)
    ys = {"mutation": 2.5, "coverage": 1.5, "blind": 0.5}
    for m in config.get("modes", MODES):
        _box(ax, 8.0, ys[m], 2.2, 0.72, f"{m.capitalize()} feedback\nx {config.get('iterations', 4)} rounds",
             MODE_COLOR[m], fs)
        _arrow(ax, (6.28, 1.5), (6.88, ys[m]))
    _arrow(ax, (2.08, 1.5), (2.43, 1.5))
    _arrow(ax, (4.18, 1.5), (4.53, 1.5))
    ax.set_ylim(-0.45, 3.0)
    ax.text(5.0, -0.32, "Paired design: every mode starts from the same suite, so each target yields one paired "
            "observation per mode", ha="center", fontsize=fs - 1.5, color=INK2, style="italic")
    fig.tight_layout()
    return fig


# --------------------------------------------------------------------------
# Tables
# --------------------------------------------------------------------------
def _loc(path: Path) -> int:
    src = path.read_text(encoding="utf-8")
    tree = ast.parse(src)
    lines = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.stmt) and not (isinstance(node, ast.Expr) and isinstance(getattr(node, "value", None),
                                                                                         ast.Constant)):
            lines.add(node.lineno)
    return len(lines)


def benchmark_table(results: list[dict]) -> str:
    seen = {}
    for r in results:
        if r.get("target_path") and r["target"] not in seen and r["suite"] in ("custom", "humaneval"):
            seen[r["target"]] = (r["suite"], Path(r["target_path"]), r["total_mutants"])
    hand = sorted((t, v) for t, v in seen.items() if v[0] == "custom")
    he = [v for v in seen.values() if v[0] == "humaneval"]
    lines = [r"\begin{tabular}{llrr}", r"\toprule",
             r"\textbf{Program} & \textbf{Kind} & \textbf{Statements} & \textbf{Mutants} \\", r"\midrule"]
    for t, (_, p, n) in hand:
        kind = "class" if "class " in p.read_text(encoding="utf-8") else "function"
        lines.append(rf"{t.replace('_', chr(92) + '_')} & {kind} & {_loc(p) if p.exists() else '--'} & {n} \\")
    if he:
        locs = [_loc(p) for _, p, _ in he if p.exists()]
        muts = [n for *_, n in he]
        lines.append(r"\midrule")
        lines.append(rf"HumanEval ({len(he)} problems) & function & {min(locs)}--{max(locs)} (median "
                     rf"{sorted(locs)[len(locs) // 2]}) & {min(muts)}--{max(muts)} (total {sum(muts)}) \\")
    lines += [r"\bottomrule", r"\end{tabular}"]
    return "% Target programs (statements = executable statements).\n" + "\n".join(lines) + "\n"


def operators_def_table(results: list[dict]) -> str:
    counts = Counter()
    done = set()
    for r in results:
        p = Path(r.get("target_path", ""))
        if p.exists() and r["target"] not in done and r["suite"] in ("custom", "humaneval"):
            done.add(r["target"])
            counts.update(m.operator for m in generate_mutants(p.read_text(encoding="utf-8")))
    lines = [r"\begin{tabular}{llllr}", r"\toprule",
             r"\textbf{Op.} & \textbf{Name} & \textbf{Original} & \textbf{Mutant} & \textbf{Mutants} \\", r"\midrule"]
    for op, name, a, b in OPERATOR_INFO:
        lines.append(rf"{op} & {name} & \texttt{{{a}}} & \texttt{{{b}}} & {counts.get(op, 0)} \\")
    lines += [r"\midrule", rf"\multicolumn{{4}}{{l}}{{Total (after Trivial Compiler Equivalence)}} & {sum(counts.values())} \\",
              r"\bottomrule", r"\end{tabular}"]
    return "% Mutation operators (MutPy-style), with counts over the study's target programs.\n" + "\n".join(lines) + "\n"


def design_table(config: dict, results: list[dict]) -> str:
    n = Counter(r["suite"] for r in results if r["mode"] == results[0]["mode"] and r.get("repeat", 1) == 1)
    rows = [("LLM", results[0]["model"].split(":", 1)[-1]),
            ("Target programs", f"{n.get('custom', 0)} hand-written + {n.get('humaneval', 0)} HumanEval"
             + (f" + {n['humaneval_renamed']} renamed" if n.get("humaneval_renamed") else "")),
            ("Repeats", str(config.get("repeats", 1))),
            ("Feedback modes", ", ".join(config.get("modes", MODES))),
            ("Feedback rounds", f"{config.get('iterations', 4)} (stop early at 100\\%)"),
            ("Survivors per prompt", str(config.get("survivors_per_prompt", 10))),
            ("Mutation operators", "9 (AOR, ROR, LCR, COI, UOD, CRP, ASR, SDL, RVR)"),
            ("Oracle", "generated tests failing on the original code are removed"),
            ("Statistics", "Friedman; paired Wilcoxon + Holm; Vargha-Delaney $\\hat{A}_{12}$; bootstrap CI"),
            ("Jobs", f"{len(results)} (target $\\times$ repeat $\\times$ mode)")]
    body = "\n".join(rf"{k} & {v} \\" for k, v in rows)
    return ("% Experimental settings of the run.\n\\begin{tabular}{@{}l>{\\raggedright\\arraybackslash}p{0.6\\columnwidth}@{}}\n\\toprule\n\\textbf{Setting} & "
            "\\textbf{Value} \\\\\n\\midrule\n" + body + "\n\\bottomrule\n\\end{tabular}\n")


def example_feedback(results: list[dict], run_id: str) -> tuple[str, str] | None:
    """A real excerpt of a mutation-feedback prompt: survivors after iteration 0
    of a hand-written target (prefers next_date / triangle)."""
    prefer = ["next_date", "triangle", "commission", "shopping_cart"]
    cands = sorted([r for r in results if r["mode"] == "mutation" and r.get("repeat", 1) == 1],
                   key=lambda r: (prefer.index(r["target"]) if r["target"] in prefer else 99))
    for r in cands:
        files = job_files(r, run_id)
        if not files:
            continue
        surv = json.loads(files[0].read_text(encoding="utf-8"))["survivors"]
        if len(surv) >= 2:
            text = format_survivors(pick_survivors(surv, 3))
            return r["target"], text
    return None


def example_feedback_tex(target: str, text: str) -> str:
    safe = _wrap_feedback(text, 88).replace("\\", "/")
    return ("% Excerpt of a real mutation-feedback prompt (surviving mutants after iteration 0).\n"
            f"% Target: {target}. Needs \\usepackage{{fancyvrb}} or use verbatim as below.\n"
            "\\begin{footnotesize}\n\\begin{verbatim}\n" + safe + "\n\\end{verbatim}\n\\end{footnotesize}\n")


def _wrap_feedback(text: str, width: int = 92) -> str:
    import textwrap
    out = []
    for line in text.splitlines():
        indent = " " * (len(line) - len(line.lstrip()) + 2) if line.startswith("  ") else "    "
        out += textwrap.wrap(line, width, subsequent_indent=indent) or [""]
    return "\n".join(out)


def fig_example_feedback(target: str, text: str, single: float, double: float, fs: float = 7.0):
    lines = _wrap_feedback(text).splitlines()
    fig = plt.figure(figsize=(double, 0.17 * len(lines) + 0.6))
    fig.text(0.01, 0.97, f"Mutation feedback shown to the LLM (real excerpt, target: {target})",
             fontsize=fs + 1, weight="bold", color=INK, va="top")
    fig.text(0.01, 0.86, "\n".join(lines), family="monospace", fontsize=fs, color=INK, va="top")
    return fig
