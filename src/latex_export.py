"""
Export a finished run into the LaTeX paper (paper/results/<name>/).

    python make_figures.py results\\<run_id> --export main

writes
    paper/results/main/figures/*.pdf   vector figures (fonts embedded)
    paper/results/main/macros.tex      every key number as a LaTeX command
    paper/results/main/figures.tex     figure environments with \\label{fig:main-...}
    paper/results/main/tables.tex      table environments with \\label{tab:main-...}
    paper/results/main/*.tex           the raw tabulars (used by tables.tex)
    paper/results/main/LABELS.txt      list of labels and macros to cite

In main.tex:
    \\input{results/main/macros}        (in the preamble or before first use)
    \\input{results/main/figures}       (where the figures should go)
    \\input{results/main/tables}
and cite them with Fig.~\\ref{fig:main-score-iter}, Table~\\ref{tab:main-stats},
or numbers such as \\MainCompOneAllDiff. Re-running the export updates everything.
"""
from __future__ import annotations

import re
import shutil
from pathlib import Path

from src.analysis import COMPARISONS, CONTAMINATION, write_analysis
from src.paths import PAPER_RESULTS_DIR

NUM_WORDS = {"1": "One", "2": "Two", "3": "Three", "4": "Four", "5": "Five", "6": "Six",
             "7": "Seven", "8": "Eight"}
SUBSET_WORDS = {"all": "All", "hand-written": "Hand", "HumanEval": "HumanEval",
                "HumanEval (renamed)": "Renamed", "all, adjusted": "Adjusted", "headroom": "Headroom",
                "contamination": "Contam"}

FIGURES = [  # file stem, label suffix, double-column?, caption
    ("fig1_score_by_iteration", "score-iter", True,
     "Mean mutation score per iteration for each feedback mode (shaded: 95\\% bootstrap CI over target programs)."),
    ("fig2_score_distribution", "score-dist", False,
     "Per-target mutation score of the vanilla prompt (iteration~0), of each feedback mode after the final "
     "iteration, and of HumanEval's human-written tests."),
    ("fig3_paired_scatter", "paired", True,
     "Final mutation score per target program: mutation feedback (y) against blind and coverage feedback (x). "
     "Points above the diagonal favor mutation feedback."),
    ("fig4_survivor_diagnosis", "diagnosis", False,
     "Surviving mutants by root cause (reach, infect, detect), summed over targets and repeats."),
    ("fig5_operator_kill_rate", "operators", False,
     "Share of mutants killed per mutation operator at iteration~0 and after the final iteration (mutation feedback)."),
    ("fig6_cost_vs_score", "cost", False,
     "Mean cumulative LLM tokens per target against mean mutation score; labels give the iteration."),
    ("fig7_custom_targets", "custom", True,
     "Mutation score per iteration for each hand-written target program (mean over repeats)."),
    ("fig8_coverage_vs_mutation", "coverage", False,
     "Line coverage against mutation score of every final test suite: high coverage does not imply a high mutation score."),
    ("fig9_contamination", "contamination", True,
     "Mutation score on original HumanEval problems against their renamed variants."),
    ("fig10_forest", "forest", True,
     "Mean difference in mutation score with 95\\% bootstrap CI for each paired comparison and target set "
     "(filled markers: significant after Holm correction)."),
    ("fig11_wrong_oracles", "wrong-oracles", False,
     "Generated tests that failed on the original program (wrong oracles) per target during the feedback "
     "rounds, by mode (mean, 95\\% CI)."),
    ("method_pipeline", "pipeline", True,
     "The mutation-guided test generation loop: tests are generated, validated on the original program, "
     "mutation-analyzed, and surviving mutants are diagnosed and fed back to the LLM."),
    ("method_diagnosis", "rip", True,
     "Automatic root-cause diagnosis of a surviving mutant (reach, infect, detect)."),
    ("method_design", "design", True,
     "Experimental design: every feedback mode starts from the same iteration-0 suite (paired comparison)."),
    ("validation_confusion", "validation", False,
     "Agreement between the automatic survivor diagnosis and manual labels on a random sample of surviving mutants."),
    ("method_example_feedback", "example", True,
     "Real excerpt of the mutation feedback given to the LLM after iteration 0."),
]
TABLES = [  # file, label suffix, double-column?, caption
    ("stats_table.tex", "stats", True,
     "Paired comparisons over target programs (two-sided Wilcoxon signed-rank tests, Holm-corrected within each set). "
     "$\\Delta$ is the mean difference in mutation-score points (A minus B)."),
    ("modes_table.tex", "modes", False, "Mean mutation score (\\%) and LLM tokens per target, by feedback mode."),
    ("diagnosis_table.tex", "diagnosis", False, "Surviving mutants by root cause, summed over targets and repeats."),
    ("operator_table.tex", "operators", False, "Mutants killed per mutation operator (mutation feedback)."),
    ("benchmark_table.tex", "benchmark", False, "Target programs used in the study."),
    ("operators_def_table.tex", "operator-defs", True, "Mutation operators, with an example and the number of mutants each produced."),
    ("design_table.tex", "settings", False, "Experimental settings."),
]


def _cmd(name: str, value) -> str:
    return f"\\newcommand{{\\{name}}}{{{value}}}"


def _macro_name(prefix: str, cid: str, subset: str, field: str) -> str:
    kind = "Comp" if cid.startswith("C") else "Contam"
    return f"{prefix}{kind}{NUM_WORDS[cid[1:]]}{SUBSET_WORDS.get(subset, 'X')}{field}"


def _fmt_p(p: float) -> str:
    """p-value that works in text and in math mode."""
    return r"\ensuremath{<}0.001" if p < 0.001 else f"{p:.3f}"


def _fmt_p_eq(p: float) -> str:
    """p-value with its relation, for use as $p\\MacroPEq$ -> p = 0.051 / p < 0.001."""
    return r"\ensuremath{<}0.001" if p < 0.001 else f"\\ensuremath{{=}}{p:.3f}"


def _modes_table(rows: list[dict]) -> str:
    main = [r for r in rows if r["suite"] in ("custom", "humaneval")]
    lines = [r"\begin{tabular}{lrrr}", r"\toprule",
             r"\textbf{Mode} & \textbf{All} & \textbf{Hand-written} & \textbf{Tokens} \\", r"\midrule"]
    def mean_of(key, rs):
        v = [r[key] for r in rs if key in r]
        return sum(v) / len(v) * 100 if v else float("nan")
    hand = [r for r in main if r["suite"] == "custom"]
    lines.append(rf"Vanilla prompt (iteration 0) & {mean_of('initial', main):.1f} & {mean_of('initial', hand):.1f} & -- \\")
    for m, label in (("mutation", "Mutation feedback"), ("coverage", "Coverage feedback"), ("blind", "Blind feedback")):
        if any(f"final_{m}" in r for r in main):
            tok = [r[f"tokens_{m}"] for r in main if f"tokens_{m}" in r]
            lines.append(rf"{label} & {mean_of(f'final_{m}', main):.1f} & {mean_of(f'final_{m}', hand):.1f} & "
                         rf"{sum(tok) / len(tok):,.0f} \\".replace(",", "{,}"))
    if any("human" in r for r in main):
        lines.append(rf"HumanEval human tests & {mean_of('human', main):.1f} & -- & -- \\")
    lines += [r"\bottomrule", r"\end{tabular}"]
    return "\n".join(lines) + "\n"


def export(run_dir: Path, name: str) -> Path:
    if not re.fullmatch(r"[A-Za-z]+", name):
        raise ValueError("Export name must contain letters only (it becomes part of LaTeX macro names), "
                         "e.g. main, contamination, qwen.")
    prefix = name[0].upper() + name[1:]
    rows, comps, costs, corr = write_analysis(run_dir)
    out = PAPER_RESULTS_DIR / name
    (out / "figures").mkdir(parents=True, exist_ok=True)
    rel = f"results/{name}"                       # path as seen from paper/main.tex

    # ---- figures ----
    fig_blocks, labels = [], []
    (out / "snippets").mkdir(exist_ok=True)
    for stem, suffix, wide, caption in FIGURES:
        src = run_dir / "figures" / f"{stem}.pdf"
        if not src.exists():
            continue
        shutil.copy2(src, out / "figures" / f"{stem}.pdf")
        env = "figure*" if wide else "figure"
        width = r"\textwidth" if wide else r"\columnwidth"
        label = f"fig:{name}-{suffix}"
        labels.append(f"{label:<32} {stem}.pdf")
        fig_blocks.append(f"\\begin{{{env}}}[t]\n\\centering\n"
                          f"\\includegraphics[width={width}]{{{rel}/figures/{stem}.pdf}}\n"
                          f"\\caption{{{caption}}}\n\\label{{{label}}}\n\\end{{{env}}}\n")
    for block in fig_blocks:
        lab = block.split("\\label{fig:")[1].split("}")[0].split("-", 1)[1]
        (out / "snippets" / f"fig-{lab}.tex").write_text(block, encoding="utf-8")
    (out / "figures.tex").write_text(f"% Generated from run {run_dir.name}. Do not edit: re-run the export.\n"
                                     + "\n".join(fig_blocks), encoding="utf-8")

    # ---- tables ----
    (run_dir / "modes_table.tex").write_text(_modes_table(rows), encoding="utf-8")
    tab_blocks = []
    for fname, suffix, wide, caption in TABLES:
        src = run_dir / fname
        if not src.exists():
            continue
        shutil.copy2(src, out / fname)
        env = "table*" if wide else "table"
        width = r"\textwidth" if wide else r"\columnwidth"
        label = f"tab:{name}-{suffix}"
        labels.append(f"{label:<32} {fname}")
        body = (f"\\input{{{rel}/{fname[:-4]}}}" if fname == "design_table.tex"   # wraps its own text
                else f"\\resizebox{{{width}}}{{!}}{{\\input{{{rel}/{fname[:-4]}}}}}")
        tab_blocks.append(f"\\begin{{{env}}}[t]\n\\caption{{{caption}}}\n\\label{{{label}}}\n\\centering\n"
                          f"\\footnotesize\n{body}\n\\end{{{env}}}\n")
    if (run_dir / "example_feedback.tex").exists():
        shutil.copy2(run_dir / "example_feedback.tex", out / "example_feedback.tex")
        labels.append(f"{'(verbatim)':<32} example_feedback.tex  -> \\input{{{rel}/example_feedback}}")
    if (run_dir / "figures_slides").exists():
        shutil.copytree(run_dir / "figures_slides", out / "figures_slides", dirs_exist_ok=True)
    for block in tab_blocks:
        lab = block.split("\\label{tab:")[1].split("}")[0].split("-", 1)[1]
        (out / "snippets" / f"tab-{lab}.tex").write_text(block, encoding="utf-8")
    (out / "tables.tex").write_text(f"% Generated from run {run_dir.name}. Do not edit: re-run the export.\n"
                                    + "\n".join(tab_blocks), encoding="utf-8")

    # ---- macros: every key number ----
    m = [f"% Key numbers from run {run_dir.name}. Generated; do not edit. Usage: \\{prefix}CompOneAllDiff",
         "% Diff = mean difference in mutation-score points (A minus B); CI = 95% bootstrap CI;",
         "% P = Holm-adjusted p; Aab = Vargha-Delaney A12; N = targets; Better/Worse/Ties = target counts."]
    main = [r for r in rows if r["suite"] in ("custom", "humaneval")]
    reps = max((r["repeats"] for r in rows), default=0)
    m += [_cmd(f"{prefix}NTargets", len(main)), _cmd(f"{prefix}NHand", sum(r["suite"] == "custom" for r in main)),
          _cmd(f"{prefix}NHumanEval", sum(r["suite"] == "humaneval" for r in main)), _cmd(f"{prefix}NRepeats", reps),
          _cmd(f"{prefix}NHeadroom", sum(r["initial"] < 1.0 for r in main))]
    for key, word in (("initial", "Vanilla"), ("final_mutation", "Mutation"), ("final_coverage", "Coverage"),
                      ("final_blind", "Blind"), ("human", "Human")):
        v = [r[key] for r in main if key in r]
        if v:
            m.append(_cmd(f"{prefix}Mean{word}", f"{sum(v) / len(v) * 100:.1f}"))
    for c in comps:
        base = _macro_name(prefix, c["id"], c["subset"], "")
        m += [_cmd(base + "Diff", f"{c['mean_diff'] * 100:+.1f}"),
              _cmd(base + "CI", f"[{c['ci95_low'] * 100:+.1f}, {c['ci95_high'] * 100:+.1f}]"),
              _cmd(base + "P", _fmt_p(c["p_holm"])), _cmd(base + "PRaw", _fmt_p(c["p"])),
              _cmd(base + "PEq", _fmt_p_eq(c["p_holm"])), _cmd(base + "PRawEq", _fmt_p_eq(c["p"])),
              _cmd(base + "Aab", f"{c['a12']:.2f}"), _cmd(base + "Mag", c["a12_magnitude"]),
              _cmd(base + "N", c["n_targets"]), _cmd(base + "Better", c["a_better"]),
              _cmd(base + "Worse", c["b_better"]), _cmd(base + "Ties", c["ties"])]
    if corr:
        m += [_cmd(f"{prefix}Rho", f"{corr['rho']:.2f}"),
              _cmd(f"{prefix}RhoCI", f"[{corr['ci_low']:.2f}, {corr['ci_high']:.2f}]"),
              _cmd(f"{prefix}FullCovSuites", corr["full_coverage_points"]),
              _cmd(f"{prefix}CovPoints", corr["n_points"])]
        if corr["full_coverage_points"]:
            m += [_cmd(f"{prefix}FullCovMinMS", f"{corr['full_coverage_ms_min'] * 100:.1f}"),
                  _cmd(f"{prefix}FullCovMaxMS", f"{corr['full_coverage_ms_max'] * 100:.1f}")]
    import json as _json
    omni_file = run_dir / "omnibus.json"
    for f in (_json.loads(omni_file.read_text(encoding="utf-8")) if omni_file.exists() else []):
        w = SUBSET_WORDS.get(f["subset"], "X")
        m += [_cmd(f"{prefix}Friedman{w}Chi", f"{f['statistic']:.2f}"), _cmd(f"{prefix}Friedman{w}P", _fmt_p(f["p"])),
              _cmd(f"{prefix}Friedman{w}PEq", _fmt_p_eq(f["p"])), _cmd(f"{prefix}Friedman{w}W", f"{f['kendall_w']:.2f}"),
              _cmd(f"{prefix}Friedman{w}N", f["n"])]
    for c in costs:
        w = c["mode"].capitalize()
        m += [_cmd(f"{prefix}Tok{w}", f"{c['feedback_tokens']:,}".replace(",", "{,}")),
              _cmd(f"{prefix}Kills{w}", c["extra_mutants_killed"]),
              _cmd(f"{prefix}TokPerKill{w}", f"{c['tokens_per_extra_kill']:,.0f}".replace(",", "{,}")
                   if c["tokens_per_extra_kill"] else "n/a"),
              _cmd(f"{prefix}WrongOracles{w}", c["wrong_oracle_tests_removed"])]
    (out / "macros.tex").write_text("\n".join(m) + "\n", encoding="utf-8")

    legend = [f"{cid}: {lbl}" for cid, lbl, _, _ in COMPARISONS] + [f"{k}: {lbl}" for k, lbl, _ in CONTAMINATION]
    (out / "LABELS.txt").write_text(
        f"Exported from run {run_dir.name}\n\nIn paper/main.tex:\n"
        f"  \\input{{{rel}/macros}}   \\input{{{rel}/figures}}   \\input{{{rel}/tables}}\n\n"
        "Labels (cite with Fig.~\\ref{...} / Table~\\ref{...}):\n  " + "\n  ".join(labels) +
        f"\n\nOne figure or table at a time: \\input{{{rel}/snippets/fig-<name>}} or tab-<name> "
        f"(see the snippets folder).\n\nNumber macros: see macros.tex. Pattern: \\{prefix}Comp<One..Eight><All|Hand|HumanEval|Adjusted|Headroom>"
        "<Diff|CI|P|PEq|PRaw|PRawEq|Aab|Mag|N|Better|Worse|Ties>  (write $p\\...PEq$ for p = 0.051 / p < 0.001)\n  e.g. \\" + prefix + "CompOneAllDiff, \\" + prefix +
        "CompFourHeadroomP, \\" + prefix + "ContamOneContamDiff\n\nComparisons:\n  " + "\n  ".join(legend) + "\n",
        encoding="utf-8")
    return out
