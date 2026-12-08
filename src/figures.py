"""
Figures and tables for the report, built from a finished run folder.

results/<run_id>/figures/  (each as vector .pdf for LaTeX and .png for Word/slides)
  fig1_score_by_iteration     mean mutation score per iteration with 95% CI band (RQ3)
  fig2_score_distribution     per-target final scores: vanilla, blind, mutation, human tests
  fig3_paired_scatter         every target: blind / coverage (x) vs. mutation feedback (y)
  fig4_survivor_diagnosis     why mutants survived: reach / infect / detect (Gap 2)
  fig5_operator_kill_rate     kill rate per mutation operator, start vs. final (RQ4)
  fig6_cost_vs_score          mean cumulative tokens vs. mean score (Gap 4)
  fig7_custom_targets         per-target curves for the hand-written targets
  fig8_coverage_vs_mutation   line coverage vs. mutation score of every final suite
  fig9_contamination          original vs. renamed HumanEval problems
results/<run_id>/
  stats_summary.txt, stats_comparisons.csv, stats_table.tex     (see analysis.py)
  per_target_means.csv, diagnosis_table.tex, operator_table.tex, operator_kill_rate.csv
  report.pdf                  everything above in one PDF

Fonts are embedded (IEEE PDF eXpress); widths match IEEE columns
(single 3.5 in, double 7.16 in). Requires matplotlib.
"""
from __future__ import annotations

import csv
import json
import random
import textwrap
from collections import Counter, defaultdict
from pathlib import Path
from statistics import mean

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.backends.backend_pdf import PdfPages  # noqa: E402

from src.analysis import COMPARISONS, MODES, SUITE_NAME, job_files, load_run, write_analysis  # noqa: E402
from src.paths import RESULTS_DIR  # noqa: E402
from src.mutator import generate_mutants  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent

# Colorblind-validated categorical slots (fixed order), plus neutral gray.
BLUE, ORANGE, AQUA, YELLOW, MAGENTA, VIOLET = "#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4", "#6250d6"
GRAY, INK, INK2, GRID = "#8a8985", "#0b0b0b", "#52514e", "#e4e3de"
MODE_COLOR = {"mutation": BLUE, "blind": ORANGE, "coverage": AQUA}
MODE_LABEL = {"mutation": "Mutation feedback", "coverage": "Coverage feedback", "blind": "Blind feedback (ablation)"}
MODE_MARKER = {"mutation": "o", "coverage": "D", "blind": "s"}
DIAG = [
    ("not_reached", "Not reached", BLUE),
    ("reached_not_infected", "Reached, not infected", ORANGE),
    ("infected_not_detected", "Infected, not detected", AQUA),
    ("reached_unmeasured", "Reached (infection not measured)", YELLOW),
    ("unknown", "Unknown", MAGENTA),
]
SINGLE, DOUBLE = 3.5, 7.16

plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["Times New Roman", "Times", "Nimbus Roman", "TeX Gyre Termes", "DejaVu Serif"],
    "font.size": 8, "axes.titlesize": 8, "axes.labelsize": 8,
    "xtick.labelsize": 7, "ytick.labelsize": 7, "legend.fontsize": 7,
    "axes.edgecolor": INK2, "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6,
    "axes.axisbelow": True, "legend.frameon": False,
    "pdf.fonttype": 42, "ps.fonttype": 42,
    "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})


def _line_style(mode):
    """Each mode differs by color, line pattern and marker (readable in grayscale)."""
    if mode == "blind":
        return dict(color=ORANGE, lw=1.4, ls=(0, (3, 2)), marker="s", ms=3.2, mec="white", mew=0.6, zorder=5)
    if mode == "coverage":
        return dict(color=AQUA, lw=1.5, ls=(0, (5, 1.5, 1, 1.5)), marker="D", ms=3.2, mec="white", mew=0.6, zorder=4)
    return dict(color=BLUE, lw=1.8, marker="o", ms=4, mec="white", mew=0.8, zorder=3)


def _nice(name: str) -> str:
    return name.replace("_", " ")


def _save(fig, out: Path, name: str, pdf: PdfPages | None):
    fig.savefig(out / f"{name}.pdf")
    fig.savefig(out / f"{name}.png", dpi=220)
    if pdf is not None:
        pdf.savefig(fig)
    plt.close(fig)


def _boot_ci(values, seed=565, b=2000):
    if len(values) < 2:
        return values[0], values[0]
    rng = random.Random(seed)
    ms = sorted(mean(rng.choice(values) for _ in values) for _ in range(b))
    return ms[int(0.025 * b)], ms[int(0.975 * b) - 1]


def latest_run() -> Path:
    runs = [p for p in RESULTS_DIR.iterdir() if p.is_dir() and (p / "summary.json").exists()]
    if not runs:
        raise FileNotFoundError("No finished runs in results/. Run run_experiment.py first.")
    return max(runs, key=lambda p: p.stat().st_mtime)


# --------------------------------------------------------------------------
# Data helpers
# --------------------------------------------------------------------------
def _curves(results, n_iter):
    """target -> mode -> mean score per iteration (carry-forward after early stop)."""
    acc = defaultdict(lambda: defaultdict(list))
    for r in results:
        sc = [h["mutation_score"] for h in r["history"]]
        sc += [sc[-1]] * (n_iter + 1 - len(sc))
        acc[r["target"]][r["mode"]].append(sc[: n_iter + 1])
    return {t: {m: [mean(col) for col in zip(*runs)] for m, runs in d.items()} for t, d in acc.items()}


def _token_curves(results, n_iter):
    acc = defaultdict(lambda: defaultdict(list))
    for r in results:
        cum, xs = 0, []
        for h in r["history"]:
            cum += h["input_tokens"] + h["output_tokens"]
            xs.append(cum)
        xs += [xs[-1]] * (n_iter + 1 - len(xs))
        acc[r["target"]][r["mode"]].append(xs[: n_iter + 1])
    return {t: {m: [mean(col) for col in zip(*runs)] for m, runs in d.items()} for t, d in acc.items()}


def _job_dir(r, run_id):
    files = job_files(r, run_id)
    return files[0].parent if files else Path("/nonexistent")


def _target_path(r):
    if r.get("target_path"):
        return Path(r["target_path"])
    for d in ("targets", "targets_humaneval"):
        if (ROOT / d / f"{r['target']}.py").exists():
            return ROOT / d / f"{r['target']}.py"
    return None


# --------------------------------------------------------------------------
# Figures
# --------------------------------------------------------------------------
def fig_score_by_iteration(results, modes, n_iter):
    curves = _curves(results, n_iter)
    suites = sorted({r["suite"] for r in results})
    main = sorted({r["target"] for r in results if r["suite"] in ("custom", "humaneval")})
    panels = [("All targets", main)] if main else []
    if len(suites) > 1:
        for s in suites:
            panels.append((f"{SUITE_NAME[s][0].upper() + SUITE_NAME[s][1:]}",
                           sorted({r["target"] for r in results if r["suite"] == s})))
    panels = panels[:4]
    fig, axes = plt.subplots(1, len(panels), figsize=(SINGLE if len(panels) == 1 else DOUBLE, 2.3),
                             sharey=True, squeeze=False)
    for ax, (title, tgts) in zip(axes[0], panels):
        lo_all = 100
        for m in modes:
            per_t = [curves[t][m] for t in tgts if m in curves[t]]
            if not per_t:
                continue
            xs = list(range(n_iter + 1))
            ys = [mean(col) * 100 for col in zip(*per_t)]
            cis = [_boot_ci([v * 100 for v in col]) for col in zip(*per_t)]
            ax.fill_between(xs, [c[0] for c in cis], [c[1] for c in cis], color=MODE_COLOR[m],
                            alpha=0.13, lw=0, zorder=2)
            ax.plot(xs, ys, label=MODE_LABEL[m], **_line_style(m))
            lo_all = min(lo_all, min(c[0] for c in cis))
        ax.set_title(f"{title} (n = {len(tgts)})", color=INK, fontsize=7.5)
        ax.set_xlabel("Iteration")
        ax.set_xticks(range(n_iter + 1))
        ax.grid(axis="x", visible=False)
        ax.set_ylim(max(0, (lo_all // 10) * 10 - 5), 101)
    axes[0][0].set_ylabel("Mean mutation score (%)")
    h, lab = axes[0][0].get_legend_handles_labels()
    fig.legend(h, lab, loc="upper center", ncol=len(modes), bbox_to_anchor=(0.5, 1.05))
    fig.tight_layout(rect=(0, 0, 1, 0.9))
    return fig


def fig_score_distribution(rows, modes):
    rows = [r for r in rows if r["suite"] in ("custom", "humaneval")]
    groups = [("Vanilla\n(iter. 0)", "initial", GRAY)]
    for m, lbl in (("blind", "Blind"), ("coverage", "Coverage"), ("mutation", "Mutation")):
        if m in modes:
            groups.append((f"{lbl}\nfeedback", f"final_{m}", MODE_COLOR[m]))
    if any("human" in r for r in rows):
        groups.append(("HumanEval\nhuman tests", "human", VIOLET))
    fig, ax = plt.subplots(figsize=(SINGLE if len(groups) <= 4 else DOUBLE * 0.62, 2.4))
    rng = random.Random(7)
    for i, (label, key, color) in enumerate(groups):
        vals = [r[key] * 100 for r in rows if key in r]
        if not vals:
            continue
        bp = ax.boxplot([vals], positions=[i], widths=0.5, showfliers=False, patch_artist=True,
                        medianprops=dict(color=INK, lw=1.2), whiskerprops=dict(color=INK2, lw=0.8),
                        capprops=dict(color=INK2, lw=0.8))
        for b in bp["boxes"]:
            b.set(facecolor=color, alpha=0.25, edgecolor=color, lw=1)
        ax.scatter([i + rng.uniform(-0.16, 0.16) for _ in vals], vals, s=7, color=color,
                   edgecolor="white", lw=0.3, zorder=3)
        ax.text(i, 101.5, f"mean {mean(vals):.1f}", ha="center", fontsize=6, color=INK2)
    ax.set_xticks(range(len(groups)), [g[0] for g in groups])
    ax.set_ylabel("Mutation score per target (%)")
    ax.set_ylim(top=106)
    ax.set_yticks([t for t in ax.get_yticks() if ax.get_ylim()[0] <= t <= 100])
    ax.grid(axis="x", visible=False)
    fig.tight_layout()
    return fig


def fig_paired_scatter(rows, modes):
    rows = [r for r in rows if r["suite"] in ("custom", "humaneval")]
    others = [m for m in ("blind", "coverage") if m in modes]
    fig, axes = plt.subplots(1, len(others), figsize=(SINGLE if len(others) == 1 else DOUBLE * 0.8, 3.0),
                             squeeze=False)
    for ax, other in zip(axes[0], others):
        pts = [r for r in rows if "final_mutation" in r and f"final_{other}" in r]
        lo = min([min(r[f"final_{other}"], r["final_mutation"]) for r in pts] + [1]) * 100
        lo = max(0, (lo // 10) * 10 - 2)
        ax.plot([lo, 100], [lo, 100], color=GRAY, lw=0.8, ls=(0, (2, 2)), zorder=1)
        for suite, marker, label in (("custom", "o", "Hand-written"), ("humaneval", "^", "HumanEval")):
            s_ = [r for r in pts if r["suite"] == suite]
            if s_:
                ax.scatter([r[f"final_{other}"] * 100 for r in s_], [r["final_mutation"] * 100 for r in s_],
                           marker=marker, s=18, color=INK2, alpha=0.75, edgecolor="white", lw=0.4,
                           label=f"{label} (n = {len(s_)})", zorder=3)
        above = sum(r["final_mutation"] > r[f"final_{other}"] for r in pts)
        below = sum(r["final_mutation"] < r[f"final_{other}"] for r in pts)
        ax.text(lo + 1, 99, f"mutation better: {above}", fontsize=6.5, color=BLUE, va="top")
        ax.text(99, lo + 1, f"{other} better: {below}\ntied: {len(pts) - above - below}",
                fontsize=6.5, color=MODE_COLOR[other], ha="right", va="bottom")
        ax.set_xlim(lo, 101)
        ax.set_ylim(lo, 101)
        ax.set_aspect("equal")
        ax.set_xlabel(f"Final score, {MODE_LABEL[other].split(' (')[0].lower()} (%)")
        ax.set_ylabel("Final score, mutation feedback (%)")
    h, lab = axes[0][0].get_legend_handles_labels()
    fig.legend(h, lab, loc="upper center", ncol=2, bbox_to_anchor=(0.5, 1.03))
    fig.tight_layout(rect=(0, 0, 1, 0.93))
    return fig


def fig_coverage_vs_mutation(rows, modes):
    rows = [r for r in rows if r["suite"] in ("custom", "humaneval")]
    fig, ax = plt.subplots(figsize=(SINGLE, 2.6))
    for m in modes:
        pts = [(r[f"line_cov_final_{m}"] * 100, r[f"final_{m}"] * 100) for r in rows if f"line_cov_final_{m}" in r]
        if pts:
            ax.scatter([x for x, _ in pts], [y for _, y in pts], s=14, marker=MODE_MARKER[m], color=MODE_COLOR[m],
                       alpha=0.7, edgecolor="white", lw=0.4, label=MODE_LABEL[m], zorder=3)
    ax.plot([0, 100], [0, 100], color=GRAY, lw=0.8, ls=(0, (2, 2)), zorder=1)
    ax.set_xlabel("Line coverage of final suite (%)")
    ax.set_ylabel("Mutation score of final suite (%)")
    lo = min([r.get(f"final_{m}", 1) for r in rows for m in modes] + [r.get(f"line_cov_final_{m}", 1) for r in rows for m in modes]) * 100
    lo = max(0, (lo // 10) * 10 - 5)
    ax.set_xlim(lo, 101.5)
    ax.set_ylim(lo, 101.5)
    ax.legend(loc="upper left", fontsize=6.5)
    fig.tight_layout()
    return fig


def fig_contamination(rows):
    orig = {r["target"][2:5]: r for r in rows if r["suite"] == "humaneval"}
    ren = {r["target"][2:5]: r for r in rows if r["suite"] == "humaneval_renamed"}
    common = sorted(set(orig) & set(ren))
    if len(common) < 3:
        return None
    keys = [("initial", "Vanilla prompt (iteration 0)")]
    if all("final_mutation" in orig[i] for i in common):
        keys.append(("final_mutation", "Mutation feedback (final)"))
    fig, axes = plt.subplots(1, len(keys), figsize=(SINGLE if len(keys) == 1 else DOUBLE * 0.8, 3.0), squeeze=False)
    for ax, (k, title) in zip(axes[0], keys):
        xs = [orig[i][k] * 100 for i in common]
        ys = [ren[i][k] * 100 for i in common]
        lo = max(0, (min(xs + ys) // 10) * 10 - 2)
        ax.plot([lo, 100], [lo, 100], color=GRAY, lw=0.8, ls=(0, (2, 2)), zorder=1)
        ax.scatter(xs, ys, s=16, color=VIOLET, alpha=0.75, edgecolor="white", lw=0.4, zorder=3)
        ax.set_xlim(lo, 101)
        ax.set_ylim(lo, 101)
        ax.set_aspect("equal")
        ax.set_title(f"{title}, n = {len(common)}", color=INK, fontsize=7.5)
        ax.set_xlabel("Original problem (%)")
        ax.set_ylabel("Renamed variant (%)")
        ax.text(lo + 1, 99, f"mean {mean(xs):.1f} vs {mean(ys):.1f}", fontsize=6.5, color=INK2, va="top")
    fig.tight_layout()
    return fig


def _diag_rows(results, modes):
    suites = sorted({r["suite"] for r in results})
    rows = []
    for s in suites:
        rs = [r for r in results if r["suite"] == s]
        base = [r for r in rs if r["mode"] == ("mutation" if "mutation" in modes else modes[0])]
        name = SUITE_NAME[s][0].upper() + SUITE_NAME[s][1:]
        start = Counter()
        for r in base:
            start.update({k[5:]: v for k, v in r["history"][0].items() if k.startswith("diag_")})
        rows.append((f"{name}: iteration 0", start))
        for m in modes:
            c = Counter()
            for r in rs:
                if r["mode"] == m:
                    c.update(r["final_diagnosis"])
            rows.append((f"{name}: final, {m}", c))
    return rows, 1 + len(modes)


def fig_survivor_diagnosis(results, modes):
    rows, group = _diag_rows(results, modes)
    used = [d for d in DIAG if any(c.get(d[0], 0) for _, c in rows)] or DIAG[:3]
    ypos, y = [], 0.0
    for i in range(len(rows)):
        if i and i % group == 0:
            y += 0.6
        ypos.append(y)
        y += 1
    fig, ax = plt.subplots(figsize=(SINGLE, 0.24 * len(rows) + 1.0))
    left = [0] * len(rows)
    for key, label, color in used:
        vals = [c.get(key, 0) for _, c in rows]
        ax.barh(ypos, vals, left=left, height=0.78, color=color, label=label,
                edgecolor="white", linewidth=0.8, zorder=3)
        left = [a + b for a, b in zip(left, vals)]
    for yy, total in zip(ypos, left):
        ax.text(total + max(left) * 0.01, yy, str(total), va="center", fontsize=6, color=INK2)
    ax.set_yticks(ypos, [lbl for lbl, _ in rows])
    ax.invert_yaxis()
    ax.set_xlabel("Surviving mutants (summed over targets and repeats)")
    ax.grid(axis="y", visible=False)
    ax.set_xlim(0, max(left + [1]) * 1.12)
    ax.legend(loc="lower center", bbox_to_anchor=(0.4, 1.0), ncol=2, handlelength=1)
    fig.tight_layout()
    return fig


def operator_kill_rates(results, run_id, mode):
    totals, surv0, survN = Counter(), Counter(), Counter()
    mutant_cache = {}
    for r in results:
        if r["mode"] != mode:
            continue
        d, src = _job_dir(r, run_id), _target_path(r)
        files = sorted(d.glob("mutation_iter*.json"), key=lambda p: int(p.stem[13:])) if d.exists() else []
        if not files or src is None or not src.exists():
            continue
        if src not in mutant_cache:
            mutant_cache[src] = Counter(m.operator for m in generate_mutants(src.read_text(encoding="utf-8")))
        totals.update(mutant_cache[src])
        surv0.update(s["operator"] for s in json.loads(files[0].read_text())["survivors"])
        survN.update(s["operator"] for s in json.loads(files[-1].read_text())["survivors"])
    rows = [{"operator": op, "mutants": n,
             "kill_rate_start": round(100 * (n - surv0[op]) / n, 1),
             "kill_rate_final": round(100 * (n - survN[op]) / n, 1),
             "survivors_final": survN[op]} for op, n in totals.items()]
    return sorted(rows, key=lambda r: (r["kill_rate_final"], r["kill_rate_start"]))


def fig_operator_kill_rate(op_rows, mode):
    fig, ax = plt.subplots(figsize=(SINGLE, 0.24 * len(op_rows) + 0.9))
    ys = range(len(op_rows))
    h = 0.38
    b0 = ax.barh([y - h / 2 for y in ys], [r["kill_rate_start"] for r in op_rows], height=h * 0.9,
                 color=GRAY, label="Iteration 0", zorder=3)
    b1 = ax.barh([y + h / 2 for y in ys], [r["kill_rate_final"] for r in op_rows], height=h * 0.9,
                 color=MODE_COLOR[mode], label=f"Final, {MODE_LABEL[mode].lower()}", zorder=3)
    ax.bar_label(b0, fmt="%.0f", fontsize=6, color=INK2, padding=1)
    ax.bar_label(b1, fmt="%.0f", fontsize=6, color=INK2, padding=1)
    ax.set_yticks(list(ys), [f"{r['operator']} (n={r['mutants']})" for r in op_rows])
    ax.invert_yaxis()
    ax.set_xlim(0, 110)
    ax.set_xticks(range(0, 101, 20))
    ax.set_xlabel("Mutants killed (%), summed over targets and repeats")
    ax.grid(axis="y", visible=False)
    ax.legend(loc="lower center", bbox_to_anchor=(0.45, 1.0), ncol=2)
    fig.tight_layout()
    return fig


def fig_cost_vs_score(results, modes, n_iter):
    curves, tok = _curves(results, n_iter), _token_curves(results, n_iter)
    fig, ax = plt.subplots(figsize=(SINGLE, 2.3))
    for m in modes:
        tg = [t for t in curves if m in curves[t]]
        xs = [mean(col) / 1000 for col in zip(*[tok[t][m] for t in tg])]
        ys = [mean(col) * 100 for col in zip(*[curves[t][m] for t in tg])]
        ax.plot(xs, ys, label=MODE_LABEL[m], **_line_style(m))
        for i, (x, y) in enumerate(zip(xs, ys)):
            if m == "mutation" or i == len(xs) - 1:
                ax.annotate(str(i), (x, y), textcoords="offset points", xytext=(0, 5 if m == "mutation" else -9),
                            ha="center", fontsize=5.5, color=INK2)
    ax.set_xlabel("Mean cumulative tokens per target (thousands)")
    ax.set_ylabel("Mean mutation score (%)")
    ax.legend(loc="lower right")
    fig.tight_layout()
    return fig


def fig_custom_targets(results, modes, n_iter):
    curves = _curves(results, n_iter)
    tg = sorted({r["target"] for r in results if r["suite"] == "custom"})
    if not tg or len(tg) > 12:
        return None
    cols = min(4, len(tg))
    nrows = (len(tg) + cols - 1) // cols
    fig, axes = plt.subplots(nrows, cols, figsize=(DOUBLE, 1.6 * nrows + 0.35), sharey=True, squeeze=False)
    for ax, t in zip(axes.flat, tg):
        for m in modes:
            if m in curves[t]:
                ax.plot(range(n_iter + 1), [v * 100 for v in curves[t][m]], label=MODE_LABEL[m], **_line_style(m))
        ax.set_title(_nice(t), color=INK)
        ax.set_xticks(range(n_iter + 1))
        ax.grid(axis="x", visible=False)
    lowest = min(v for t in tg for m in curves[t] for v in curves[t][m]) * 100
    for ax in axes.flat:
        ax.set_ylim(max(0, (lowest // 10) * 10 - 5), 101)
    for ax in axes[:, 0]:
        ax.set_ylabel("Mutation score (%)")
    for ax in axes[-1, :]:
        ax.set_xlabel("Iteration")
    for ax in list(axes.flat)[len(tg):]:
        ax.set_visible(False)
    h, lab = axes.flat[0].get_legend_handles_labels()
    fig.legend(h, lab, loc="upper center", ncol=len(modes), bbox_to_anchor=(0.5, 1.02))
    fig.tight_layout(rect=(0, 0, 1, 0.94))
    return fig


# --------------------------------------------------------------------------
# Tables
# --------------------------------------------------------------------------
def diagnosis_table(results, modes) -> str:
    rows, _ = _diag_rows(results, modes)
    lines = [r"\begin{tabular}{lrrrr}", r"\toprule",
             r"\textbf{Phase} & \textbf{Not reached} & \textbf{Not infected} & "
             r"\textbf{Not detected} & \textbf{Unmeasured} \\", r"\midrule"]
    for label, c in rows:
        lines.append(rf"{label} & {c.get('not_reached', 0)} & {c.get('reached_not_infected', 0)} & "
                     rf"{c.get('infected_not_detected', 0)} & {c.get('reached_unmeasured', 0)} \\")
    lines += [r"\bottomrule", r"\end{tabular}"]
    return "% Surviving mutants by root cause, summed over targets and repeats (Gap 2).\n" + "\n".join(lines) + "\n"


def operator_table(op_rows, mode) -> str:
    lines = [r"\begin{tabular}{lrrrr}", r"\toprule",
             r"\textbf{Operator} & \textbf{Mutants} & \textbf{Killed start (\%)} & "
             r"\textbf{Killed final (\%)} & \textbf{Survived} \\", r"\midrule"]
    for r in op_rows:
        lines.append(rf"{r['operator']} & {r['mutants']} & {r['kill_rate_start']:.1f} & "
                     rf"{r['kill_rate_final']:.1f} & {r['survivors_final']} \\")
    lines += [r"\bottomrule", r"\end{tabular}"]
    return f"% Kill rate per operator, summed over targets and repeats, {mode} mode.\n" + "\n".join(lines) + "\n"


def _text_page(pdf, title, lines):
    fig = plt.figure(figsize=(8.5, 11))
    fig.text(0.07, 0.95, title, fontsize=13, weight="bold", color=INK)
    y = 0.92
    for line in lines:
        for chunk in (textwrap.wrap(line, 110) or [""]):
            fig.text(0.07, y, chunk, fontsize=7.5, family="monospace", color=INK)
            y -= 0.0155
            if y < 0.05:
                with plt.rc_context({"savefig.bbox": "standard"}):
                    pdf.savefig(fig)
                plt.close(fig)
                fig, y = plt.figure(figsize=(8.5, 11)), 0.95
    with plt.rc_context({"savefig.bbox": "standard"}):
        pdf.savefig(fig)
    plt.close(fig)


def _table_pages(pdf, title, header, rows, note="", per_page=38):
    for start in range(0, max(len(rows), 1), per_page):
        chunk = rows[start:start + per_page]
        fig = plt.figure(figsize=(8.5, 11))
        fig.text(0.07, 0.95, title + (" (continued)" if start else ""), fontsize=13, weight="bold", color=INK)
        if note:
            fig.text(0.07, 0.925, note, fontsize=8, color=INK2)
        ax = fig.add_axes([0.05, 0.05, 0.9, 0.86])
        ax.axis("off")
        if chunk:
            tbl = ax.table(cellText=chunk, colLabels=header, loc="upper center", cellLoc="center")
            tbl.auto_set_font_size(False)
            tbl.set_fontsize(7)
            tbl.scale(1, 1.3)
            for (r, _), cell in tbl.get_celld().items():
                cell.set_edgecolor(GRID)
                if r == 0:
                    cell.set_text_props(weight="bold")
                    cell.set_facecolor("#f1f0ec")
        with plt.rc_context({"savefig.bbox": "standard"}):
            pdf.savefig(fig)
        plt.close(fig)


# --------------------------------------------------------------------------
# Entry point
# --------------------------------------------------------------------------
def make_all(run_dir: Path | None = None) -> Path:
    run_dir = Path(run_dir) if run_dir else latest_run()
    config, results, _ = load_run(run_dir)
    if not results:
        raise ValueError(f"{run_dir} has no results yet.")
    run_id = config.get("run_id") or run_dir.name
    modes = [m for m in MODES if any(r["mode"] == m for r in results)]
    n_iter = max(len(r["history"]) for r in results) - 1
    rows, comps, costs, corr = write_analysis(run_dir)

    out = run_dir / "figures"
    out.mkdir(exist_ok=True)
    op_mode = "mutation" if "mutation" in modes else modes[0]
    op_rows = operator_kill_rates(results, run_id, op_mode)
    (run_dir / "diagnosis_table.tex").write_text(diagnosis_table(results, modes), encoding="utf-8")
    if op_rows:
        (run_dir / "operator_table.tex").write_text(operator_table(op_rows, op_mode), encoding="utf-8")
        with (run_dir / "operator_kill_rate.csv").open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(op_rows[0].keys()))
            w.writeheader()
            w.writerows(op_rows)

    with PdfPages(run_dir / "report.pdf") as pdf:
        _text_page(pdf, "Statistical summary",
                   (run_dir / "stats_summary.txt").read_text(encoding="utf-8").splitlines())
        if comps:
            _table_pages(pdf, "Paired comparisons (Wilcoxon signed-rank, two-sided)",
                         ["Set", "ID", "n", "Mean A %", "Mean B %", "Δ pts", "95% CI", "p (Holm)", "r_rb", "A12"],
                         [[c["subset"], c["id"], c["n_targets"], f"{c['mean_a'] * 100:.1f}",
                           f"{c['mean_b'] * 100:.1f}", f"{c['mean_diff'] * 100:+.1f}",
                           f"[{c['ci95_low'] * 100:+.1f}, {c['ci95_high'] * 100:+.1f}]",
                           "<0.001" if c["p_holm"] < 0.001 else f"{c['p_holm']:.3f}",
                           f"{c['rank_biserial']:+.2f}", f"{c['a12']:.2f}"] for c in comps],
                         note="Comparison IDs are defined in the statistical summary (A minus B, in points).")
        _table_pages(pdf, "Per-target mean scores (averaged over repeats)",
                     ["Target", "Suite", "Reps", "Mutants", "Iter 0 %"]
                     + [f"Final {m} %" for m in modes] + (["Human %"] if any("human" in r for r in rows) else []),
                     [[r["target"][:28], r["suite"], r["repeats"], r["mutants"], f"{r['initial'] * 100:.1f}"]
                      + [f"{r.get(f'final_{m}', float('nan')) * 100:.1f}" for m in modes]
                      + ([f"{r['human'] * 100:.1f}" if "human" in r else "-"]
                         if any("human" in x for x in rows) else []) for r in rows])
        if op_rows:
            _table_pages(pdf, f"Kill rate by mutation operator ({op_mode} mode)",
                         ["Operator", "Mutants", "Killed iter 0 %", "Killed final %", "Survivors"],
                         [[r["operator"], r["mutants"], r["kill_rate_start"], r["kill_rate_final"],
                           r["survivors_final"]] for r in op_rows])

        for name, make in _figure_jobs(results, rows, comps, modes, n_iter, op_rows, op_mode, config, run_id):
            fig = make()
            if fig is not None:
                _save(fig, out, name, pdf)
    _write_extra_tables(run_dir, results, config, run_id)
    return run_dir


# --------------------------------------------------------------------------
# Shared list of figures (used for the paper and for the slides)
# --------------------------------------------------------------------------
def _figure_jobs(results, rows, comps, modes, n_iter, op_rows, op_mode, config, run_id):
    from src import visuals_extra as vx
    single, double = SINGLE, DOUBLE
    has_cov = rows and any(k.startswith("line_cov_final_") for r in rows for k in r)
    n_t = {s: len({r["target"] for r in results if r["suite"] == s}) for s in ("custom", "humaneval")}
    ex = vx.example_feedback(results, run_id)
    fs = plt.rcParams["font.size"]
    if fs > 10:            # slides: diagrams keep their geometry, so use a moderate size
        fs = 11.5
    return [
        ("fig1_score_by_iteration", lambda: fig_score_by_iteration(results, modes, n_iter)),
        ("fig2_score_distribution", lambda: fig_score_distribution(rows, modes) if rows else None),
        ("fig3_paired_scatter", lambda: fig_paired_scatter(rows, modes)
            if rows and "mutation" in modes and len(modes) > 1 else None),
        ("fig4_survivor_diagnosis", lambda: fig_survivor_diagnosis(results, modes)),
        ("fig5_operator_kill_rate", lambda: fig_operator_kill_rate(op_rows, op_mode) if op_rows else None),
        ("fig6_cost_vs_score", lambda: fig_cost_vs_score(results, modes, n_iter)),
        ("fig7_custom_targets", lambda: fig_custom_targets(results, modes, n_iter)),
        ("fig8_coverage_vs_mutation", lambda: fig_coverage_vs_mutation(rows, modes) if has_cov else None),
        ("fig9_contamination", lambda: fig_contamination(rows) if rows else None),
        ("fig10_forest", lambda: vx.fig_forest(comps, single, double)),
        ("fig11_wrong_oracles", lambda: vx.fig_wrong_oracles(results, single, double)),
        ("method_pipeline", lambda: vx.method_pipeline(single, double, fs)),
        ("method_diagnosis", lambda: vx.method_diagnosis(single, double, fs)),
        ("method_design", lambda: vx.method_design(config or {"modes": modes, "iterations": n_iter}, n_t,
                                                   single, double, fs)),
        ("method_example_feedback", lambda: vx.fig_example_feedback(*ex, single, double, fs - 0.5) if ex else None),
    ]


def _write_extra_tables(run_dir, results, config, run_id):
    from src import visuals_extra as vx
    (run_dir / "benchmark_table.tex").write_text(vx.benchmark_table(results), encoding="utf-8")
    (run_dir / "operators_def_table.tex").write_text(vx.operators_def_table(results), encoding="utf-8")
    (run_dir / "design_table.tex").write_text(vx.design_table(config or {}, results), encoding="utf-8")
    ex = vx.example_feedback(results, run_id)
    if ex:
        (run_dir / "example_feedback.tex").write_text(vx.example_feedback_tex(*ex), encoding="utf-8")


def _fit_for_slide(fig, name: str) -> None:
    """16:9 canvas and readable text for charts; diagrams keep their own shape."""
    from matplotlib.text import Text
    if name.startswith("method_"):
        return                                           # diagrams are sized by make_slides already
    for t in fig.findobj(Text):
        if t.get_text() and t.get_fontsize() < 11:      # explicit small paper sizes
            t.set_fontsize(t.get_fontsize() * 1.9)
    fig.set_size_inches(11.5, 6.47)
    try:
        fig.tight_layout(rect=(0, 0, 1, 0.93) if fig.legends else (0, 0, 1, 1))
    except Exception:
        pass


def make_slides(run_dir: Path | None = None) -> Path:
    """Same figures, re-rendered for 16:9 slides: large fonts, PNG at 200 dpi,
    in results/<run_id>/figures_slides/."""
    global SINGLE, DOUBLE
    run_dir = Path(run_dir) if run_dir else latest_run()
    config, results, _ = load_run(run_dir)
    run_id = config.get("run_id") or run_dir.name
    modes = [m for m in MODES if any(r["mode"] == m for r in results)]
    n_iter = max(len(r["history"]) for r in results) - 1
    rows, comps, _, _ = write_analysis(run_dir)
    op_mode = "mutation" if "mutation" in modes else modes[0]
    op_rows = operator_kill_rates(results, run_id, op_mode)
    out = run_dir / "figures_slides"
    out.mkdir(exist_ok=True)
    saved = (SINGLE, DOUBLE)
    SINGLE, DOUBLE = 6.2, 11.5
    try:
        with plt.rc_context({"font.size": 15, "axes.titlesize": 15, "axes.labelsize": 15, "xtick.labelsize": 13,
                             "ytick.labelsize": 13, "legend.fontsize": 13, "lines.linewidth": 2.4,
                             "lines.markersize": 8, "font.family": "sans-serif",
                             "font.sans-serif": ["Segoe UI", "Arial", "DejaVu Sans"]}):
            for name, make in _figure_jobs(results, rows, comps, modes, n_iter, op_rows, op_mode, config, run_id):
                fig = make()
                if fig is not None:
                    _fit_for_slide(fig, name)
                    fig.savefig(out / f"{name}.png", dpi=200)
                    plt.close(fig)
    finally:
        SINGLE, DOUBLE = saved
    return out
