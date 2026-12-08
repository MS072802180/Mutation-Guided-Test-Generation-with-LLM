"""
Aggregates a run into per-target data points and runs the statistical tests.

Design (for the paper's Method section):
  * Unit of analysis = target program. Scores are averaged over the independent
    repeats first, so repeats are not counted as extra samples.
  * Paired, two-sided Wilcoxon signed-rank tests over targets; effect sizes
    (matched-pairs rank-biserial r, Vargha-Delaney A12); 95% bootstrap CI of the
    mean difference; Holm correction within each family of comparisons.
  * Iteration 0 is shared by all modes within a repeat (same prompt), so every
    mode starts from the same suite.
  * Raw mutation score = killed / all mutants (after Trivial Compiler
    Equivalence). Adjusted score = killed / detectable mutants, where a mutant
    is detectable if at least one test suite in the run (any mode, any repeat,
    or HumanEval's human tests) kills it. Mutants nobody kills are likely
    equivalent; the adjusted score removes them (sensitivity analysis).
  * "headroom" repeats the tests on targets whose iteration-0 score is below
    100%: targets solved perfectly before any feedback cannot show a
    difference between modes (pre-treatment selection, so unbiased).
  * Renamed HumanEval twins are analyzed in their own family and in the
    contamination check (original vs. renamed), never pooled with the
    originals, so no problem is counted twice.

Outputs: per_target_means.csv, stats_comparisons.csv, stats_table.tex, stats_summary.txt
"""
from __future__ import annotations

import csv
import json
from collections import defaultdict
from pathlib import Path
from statistics import mean, stdev

from src.paths import GENERATED_DIR
from src.stats import compare, friedman, holm, spearman, spearman_ci

ROOT = Path(__file__).resolve().parent.parent
MODES = ["mutation", "coverage", "blind"]

COMPARISONS = [
    ("C1", "Mutation feedback vs. blind feedback", "final_mutation", "final_blind"),
    ("C2", "Mutation feedback vs. coverage feedback", "final_mutation", "final_coverage"),
    ("C3", "Coverage feedback vs. blind feedback", "final_coverage", "final_blind"),
    ("C4", "Mutation feedback vs. vanilla prompt (iteration 0)", "final_mutation", "initial"),
    ("C5", "Coverage feedback vs. vanilla prompt (iteration 0)", "final_coverage", "initial"),
    ("C6", "Blind feedback vs. vanilla prompt (iteration 0)", "final_blind", "initial"),
    ("C7", "Mutation feedback vs. HumanEval human-written tests", "final_mutation", "human"),
    ("C8", "Vanilla prompt vs. HumanEval human-written tests", "initial", "human"),
]
CONTAMINATION = [
    ("K1", "Vanilla prompt: original vs. renamed HumanEval", "initial"),
    ("K2", "Mutation feedback (final): original vs. renamed HumanEval", "final_mutation"),
]
SUITE_NAME = {"custom": "hand-written", "humaneval": "HumanEval", "humaneval_renamed": "HumanEval (renamed)"}


def load_run(run_dir: Path):
    data = json.loads((run_dir / "summary.json").read_text(encoding="utf-8"))
    results = data["results"]
    for r in results:                     # runs made by earlier versions
        r.setdefault("repeat", 1)
        if r.get("suite") not in SUITE_NAME:   # missing, or mislabeled by the previous version
            r.pop("suite", None)
        if "suite" not in r:
            t = r["target"]
            r["suite"] = ("humaneval" if t[:2] == "he" and t[2:5].isdigit()
                          else "humaneval_renamed" if t[:2] == "hr" and t[2:5].isdigit() else "custom")
    human = {}
    if (run_dir / "human_baseline.json").exists():
        human = json.loads((run_dir / "human_baseline.json").read_text(encoding="utf-8"))
    return data.get("config", {}), results, human


def job_files(r, run_id):
    """mutation_iter*.json files of one job. The stored absolute path is tried
    first; if the data folder was moved, the path is rebuilt under GENERATED_DIR."""
    candidates = []
    if r.get("output_dir"):
        candidates.append(Path(r["output_dir"]))
    rep = f"rep{r.get('repeat', 1)}"
    candidates += [GENERATED_DIR / run_id / r["mode"] / rep / r["target"],
                   GENERATED_DIR / run_id / r["mode"] / r["target"]]
    for out in candidates:
        if out.exists():
            files = sorted(out.glob("mutation_iter*.json"), key=lambda p: int(p.stem[13:]))
            if files:
                return files
    return []


_job_files = job_files


def _killed_ids(path: Path) -> tuple[set, int]:
    d = json.loads(path.read_text(encoding="utf-8"))
    surv = {s["id"] for s in d["survivors"]}
    return set(range(1, d["total"] + 1)) - surv, d["total"]


def detectable_sets(results, human, run_id) -> dict:
    """target -> set of mutant ids killed by at least one suite (None if unknown)."""
    union = defaultdict(set)
    for r in results:
        files = _job_files(r, run_id)
        if not files:
            continue
        for f in (files[0], files[-1]):
            union[r["target"]] |= _killed_ids(f)[0]
    for t, h in human.items():
        if "survivor_ids" in h:
            union[t] |= set(range(1, h["total"] + 1)) - set(h["survivor_ids"])
    return union


def per_target(results: list[dict], human: dict, run_id: str) -> list[dict]:
    """One record per target: means over repeats (only repeats in which every
    mode finished, so comparisons stay paired)."""
    det = detectable_sets(results, human, run_id)
    modes = [m for m in MODES if any(r["mode"] == m for r in results)]
    by = defaultdict(dict)
    for r in results:
        by[(r["target"], r["repeat"])][r["mode"]] = r
    groups = defaultdict(list)
    for (target, _), d in by.items():
        if all(m in d for m in modes):
            groups[target].append(d)

    def adj(r, which):
        files = _job_files(r, run_id)
        if not files or r["target"] not in det or not det[r["target"]]:
            return None
        killed, _ = _killed_ids(files[0] if which == "initial" else files[-1])
        return len(killed & det[r["target"]]) / len(det[r["target"]])

    rows = []
    for target, reps in groups.items():
        first = next(iter(reps[0].values()))
        any_mode = lambda d: d[modes[0]]  # noqa: E731
        rec = {"target": target, "suite": first["suite"], "repeats": len(reps),
               "mutants": first["total_mutants"],
               "detectable": len(det[target]) if det.get(target) else "",
               "initial": mean(any_mode(d)["initial_score"] for d in reps)}
        a0 = [adj(any_mode(d), "initial") for d in reps]
        if all(v is not None for v in a0):
            rec["adj_initial"] = mean(a0)
        lc0 = [any_mode(d).get("initial_line_coverage") for d in reps]
        if all(v is not None for v in lc0):
            rec["line_cov_initial"] = mean(lc0)
        for m in modes:
            finals = [d[m]["final_score"] for d in reps]
            rec[f"final_{m}"] = mean(finals)
            rec[f"sd_final_{m}"] = stdev(finals) if len(finals) > 1 else 0.0
            a = [adj(d[m], "final") for d in reps]
            if all(v is not None for v in a):
                rec[f"adj_final_{m}"] = mean(a)
            for cov in ("line", "branch"):
                v = [d[m].get(f"final_{cov}_coverage") for d in reps]
                if all(x is not None for x in v):
                    rec[f"{cov}_cov_final_{m}"] = mean(v)
            rec[f"tokens_{m}"] = mean(d[m]["input_tokens"] + d[m]["output_tokens"] for d in reps)
            rec[f"wrong_oracles_{m}"] = mean(d[m]["tests_removed_failing_on_original"] for d in reps)
            rec[f"tests_{m}"] = mean(d[m]["final_tests"] for d in reps)
        if target in human:
            rec["human"] = human[target]["mutation_score"]
            if det.get(target) and "survivor_ids" in human[target]:
                k = set(range(1, human[target]["total"] + 1)) - set(human[target]["survivor_ids"])
                rec["adj_human"] = len(k & det[target]) / len(det[target])
        rows.append(rec)
    return sorted(rows, key=lambda r: (r["suite"], r["target"]))


def _family(rows, subset, prefix=""):
    out = []
    for cid, label, a, b in COMPARISONS:
        a_k, b_k = prefix + a, prefix + b
        pairs = [(r[a_k], r[b_k]) for r in rows if a_k in r and b_k in r]
        if len(pairs) < 5:
            continue
        res = compare(label, [x for x, _ in pairs], [y for _, y in pairs], a_k, b_k)
        res.update(id=cid, subset=subset)
        out.append(res)
    return out


def run_comparisons(rows: list[dict]) -> list[dict]:
    families = []
    main = [r for r in rows if r["suite"] in ("custom", "humaneval")]
    families.append(_family(main, "all"))
    suites = sorted({r["suite"] for r in rows})
    if len(suites) > 1 or "humaneval_renamed" in suites:
        for s in suites:
            families.append(_family([r for r in rows if r["suite"] == s], SUITE_NAME[s]))
    families.append(_family(main, "all, adjusted", prefix="adj_"))
    # Headroom: targets the vanilla prompt did not already solve perfectly. The
    # selection uses iteration 0 only, which precedes and is shared by all
    # modes, so it does not bias the comparison between modes.
    families.append(_family([r for r in main if r["initial"] < 1.0], "headroom"))
    # contamination check: pair heNNN with hrNNN
    orig = {r["target"][2:5]: r for r in rows if r["suite"] == "humaneval"}
    ren = {r["target"][2:5]: r for r in rows if r["suite"] == "humaneval_renamed"}
    common = sorted(set(orig) & set(ren))
    fam = []
    for kid, label, key in CONTAMINATION:
        pairs = [(orig[i][key], ren[i][key]) for i in common if key in orig[i] and key in ren[i]]
        if len(pairs) >= 5:
            res = compare(label, [x for x, _ in pairs], [y for _, y in pairs], "original", "renamed")
            res.update(id=kid, subset="contamination")
            fam.append(res)
    families.append(fam)
    out = []
    for fam in families:
        for c, p in zip(fam, holm([c["p"] for c in fam])):
            c["p_holm"] = p
        out += fam
    return out


def omnibus(rows: list[dict]) -> list[dict]:
    """Friedman test across the three feedback modes (final scores), per target
    set: the omnibus test that precedes the pairwise Wilcoxon comparisons."""
    keys = [f"final_{m}" for m in MODES]
    main = [r for r in rows if r["suite"] in ("custom", "humaneval")]
    sets = [("all", main), ("hand-written", [r for r in main if r["suite"] == "custom"]),
            ("HumanEval", [r for r in main if r["suite"] == "humaneval"]),
            ("headroom", [r for r in main if r["initial"] < 1.0])]
    out = []
    for name, rs in sets:
        rs = [r for r in rs if all(k in r for k in keys)]
        if len(rs) < 5:
            continue
        f = friedman(*[[r[k] for r in rs] for k in keys])
        f.update(subset=name, modes=MODES)
        out.append(f)
    return out


def coverage_correlation(rows: list[dict]) -> dict | None:
    """Spearman correlation between final line coverage and mutation score,
    one point per target x mode (the survey's coverage-is-not-quality claim)."""
    xs, ys = [], []
    for r in rows:
        if r["suite"] == "humaneval_renamed":
            continue
        for m in MODES:
            if f"line_cov_final_{m}" in r:
                xs.append(r[f"line_cov_final_{m}"])
                ys.append(r[f"final_{m}"])
    if len(xs) < 5:
        return None
    lo, hi = spearman_ci(xs, ys)
    full = [y for x, y in zip(xs, ys) if x >= 0.999]
    return {"n_points": len(xs), "rho": spearman(xs, ys), "ci_low": lo, "ci_high": hi,
            "full_coverage_points": len(full),
            "full_coverage_ms_min": min(full) if full else None,
            "full_coverage_ms_max": max(full) if full else None,
            "full_coverage_ms_mean": mean(full) if full else None}


def cost_summary(results: list[dict]) -> list[dict]:
    out = []
    for m in [m for m in MODES if any(r["mode"] == m for r in results)]:
        rs = [r for r in results if r["mode"] == m]
        tokens = sum(h["input_tokens"] + h["output_tokens"] for r in rs for h in r["history"][1:])
        gained = sum(r["history"][-1]["killed"] - r["history"][0]["killed"] for r in rs)
        out.append({"mode": m, "jobs": len(rs), "feedback_tokens": tokens, "extra_mutants_killed": gained,
                    "tokens_per_extra_kill": round(tokens / gained, 1) if gained > 0 else None,
                    "wrong_oracle_tests_removed": sum(r["tests_removed_failing_on_original"] for r in rs)})
    return out


def _fmt_p(p: float) -> str:
    return "<0.001" if p < 0.001 else f"{p:.3f}"


def write_analysis(run_dir: Path):
    config, results, human = load_run(run_dir)
    run_id = config.get("run_id") or run_dir.name
    rows = per_target(results, human, run_id)
    comps = run_comparisons(rows)
    costs = cost_summary(results)
    corr = coverage_correlation(rows)
    omni = omnibus(rows)

    if rows:
        fields = list(dict.fromkeys(k for r in rows for k in r))
        with (run_dir / "per_target_means.csv").open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=fields, restval="")
            w.writeheader()
            w.writerows(rows)
    cols = ["subset", "id", "comparison", "n_targets", "mean_a", "mean_b", "mean_diff", "median_diff",
            "ci95_low", "ci95_high", "a_better", "ties", "b_better", "wilcoxon_stat", "wilcoxon_n",
            "p", "p_holm", "test_method", "rank_biserial", "a12", "a12_magnitude"]
    with (run_dir / "stats_comparisons.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        w.writerows(comps)

    lines = [r"\begin{tabular}{llrrrrrl}", r"\toprule",
             r"\textbf{Set} & \textbf{ID} & $n$ & \textbf{Mean $\Delta$ (pts)} & "
             r"\textbf{95\% CI} & $p_{\mathrm{Holm}}$ & $r_{rb}$ & $\hat{A}_{12}$ \\", r"\midrule"]
    prev = None
    for c in comps:
        if prev and c["subset"] != prev:
            lines.append(r"\midrule")
        prev = c["subset"]
        lines.append(rf"{c['subset']} & {c['id']} & {c['n_targets']} & {c['mean_diff'] * 100:+.1f} & "
                     rf"[{c['ci95_low'] * 100:+.1f}, {c['ci95_high'] * 100:+.1f}] & {_fmt_p(c['p_holm'])} & "
                     rf"{c['rank_biserial']:+.2f} & {c['a12']:.2f} ({c['a12_magnitude']}) \\")
    lines += [r"\bottomrule", r"\end{tabular}"]
    legend = "\n".join(f"% {cid}: {label}" for cid, label, _, _ in COMPARISONS)
    legend += "\n" + "\n".join(f"% {kid}: {label}" for kid, label, _ in CONTAMINATION)
    (run_dir / "stats_table.tex").write_text(
        "% Paired Wilcoxon signed-rank tests over target programs (repeats averaged per target).\n"
        "% Delta = A minus B in mutation-score points; Holm correction within each set.\n"
        + legend + "\n" + "\n".join(lines) + "\n", encoding="utf-8")

    reps = sorted({r["repeat"] for r in results})
    txt = [f"Run {run_id}   model: {results[0]['model'] if results else '?'}",
           f"Targets with complete data: {len(rows)}   repeats: {len(reps)}   jobs: {len(results)}",
           "Suites: " + ", ".join(f"{SUITE_NAME[s]} {sum(r['suite'] == s for r in rows)}"
                                  for s in sorted({r['suite'] for r in rows})), ""]
    if omni:
        txt.append("Omnibus test across the three feedback modes (Friedman, final scores; Kendall's W = effect size):")
        for f in omni:
            ranks = ", ".join(f"{m} {r:.2f}" for m, r in zip(f["modes"], f["mean_ranks"]))
            txt.append(f"    [{f['subset']}] n = {f['n']}: chi2(2) = {f['statistic']:.2f}, p = {_fmt_p(f['p'])}, "
                       f"W = {f['kendall_w']:.2f}; mean ranks (higher = better): {ranks}")
        txt.append("")
    if not comps:
        txt.append("Fewer than 5 targets with complete data: no statistical tests run.\n")
    for c in comps:
        txt += [f"[{c['subset']}] {c['id']}: {c['comparison']}",
                f"    n = {c['n_targets']} targets; mean {c['mean_a'] * 100:.1f}% vs {c['mean_b'] * 100:.1f}%; "
                f"mean difference {c['mean_diff'] * 100:+.1f} pts "
                f"(95% CI {c['ci95_low'] * 100:+.1f} to {c['ci95_high'] * 100:+.1f})",
                f"    better/tied/worse: {c['a_better']}/{c['ties']}/{c['b_better']}; "
                f"Wilcoxon W = {c['wilcoxon_stat']:g} (n non-tied = {c['wilcoxon_n']}, {c['test_method']}), "
                f"p = {_fmt_p(c['p'])}, Holm-adjusted p = {_fmt_p(c['p_holm'])}",
                f"    effect size: rank-biserial r = {c['rank_biserial']:+.2f}; "
                f"A12 = {c['a12']:.2f} ({c['a12_magnitude']})", ""]
    if corr:
        txt += ["Coverage vs. mutation score (one point per target x mode, final suites):",
                f"    Spearman rho = {corr['rho']:+.2f} (95% bootstrap CI {corr['ci_low']:+.2f} to "
                f"{corr['ci_high']:+.2f}), n = {corr['n_points']}"]
        if corr["full_coverage_points"]:
            txt.append(f"    suites with 100% line coverage: {corr['full_coverage_points']}; their mutation scores "
                       f"range from {corr['full_coverage_ms_min'] * 100:.1f}% to {corr['full_coverage_ms_max'] * 100:.1f}% "
                       f"(mean {corr['full_coverage_ms_mean'] * 100:.1f}%)")
        txt.append("")
    txt.append("Cost (Gap 4): feedback-round tokens per additional mutant killed")
    for c in costs:
        txt.append(f"    {c['mode']:<9} {c['feedback_tokens']:>10,} tokens / {c['extra_mutants_killed']:>5} extra kills"
                   f" = {c['tokens_per_extra_kill'] or 'n/a'} tokens per kill; wrong-oracle tests removed: "
                   f"{c['wrong_oracle_tests_removed']}")
    txt += ["", "Notes: one data point per target (repeats averaged). Two-sided tests; Holm correction within",
            "each set. 'adjusted' = score over detectable mutants (killed by at least one suite in the run).",
            "A12 thresholds: 0.56 small, 0.64 medium, 0.71 large (Vargha & Delaney)."]
    (run_dir / "stats_summary.txt").write_text("\n".join(txt) + "\n", encoding="utf-8")
    (run_dir / "omnibus.json").write_text(json.dumps(omni, indent=1), encoding="utf-8")
    return rows, comps, costs, corr
