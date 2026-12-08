"""
Compare runs made with different models (model as a factor).

    python compare_runs.py 20261112_101500 20261114_093000

Each run must use the same targets and modes (run the same command with
--provider/--model changed). Output in results/compare_<timestamp>/:
  models_summary.txt / .csv   per model: mean scores per mode, key comparisons
  models_table.tex            LaTeX table
  fig_models.pdf/.png         mean final score per mode and model, 95% CI
  fig_advantage.pdf/.png      per-target advantage of mutation feedback, per model

Question answered: is the advantage of mutation feedback consistent across
models? For each pair of models, the per-target advantage (mutation minus
blind, and mutation minus coverage) is compared with a paired Wilcoxon test
over the targets both runs share (Holm-corrected).
"""
from __future__ import annotations

import csv
import datetime as dt
import sys
from itertools import combinations
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from src.paths import RESULTS_DIR  # noqa: E402
from src.analysis import MODES, write_analysis  # noqa: E402
from src.stats import bootstrap_ci, compare, holm  # noqa: E402


def main():
    ids = sys.argv[1:]
    if len(ids) < 2:
        sys.exit(__doc__)
    runs = []
    for rid in ids:
        d = RESULTS_DIR / rid
        if not (d / "summary.json").exists():
            sys.exit(f"Run not found: {d}")
        rows, comps, _, _ = write_analysis(d)
        import json
        model = json.loads((d / "summary.json").read_text(encoding="utf-8"))["results"][0]["model"]
        rows = [r for r in rows if r["suite"] in ("custom", "humaneval")]
        runs.append({"id": rid, "model": model, "rows": {r["target"]: r for r in rows},
                     "comps": {c["id"]: c for c in comps if c["subset"] == "all"}})
    out = RESULTS_DIR / f"compare_{dt.datetime.now():%Y%m%d_%H%M%S}"
    out.mkdir(parents=True)
    modes = [m for m in MODES if all(any(f"final_{m}" in r for r in run["rows"].values()) for run in runs)]
    common = sorted(set.intersection(*(set(r["rows"]) for r in runs)))

    txt = [f"Models compared: {', '.join(r['model'] for r in runs)}",
           f"Targets common to all runs: {len(common)}   modes: {', '.join(modes)}", ""]
    summary = []
    for run in runs:
        rs = [run["rows"][t] for t in common]
        rec = {"model": run["model"], "run": run["id"], "targets": len(rs),
               "initial": mean(r["initial"] for r in rs)}
        line = f"{run['model']}: iteration 0 {rec['initial'] * 100:.1f}%"
        for m in modes:
            rec[f"final_{m}"] = mean(r[f"final_{m}"] for r in rs)
            line += f"; {m} {rec[f'final_{m}'] * 100:.1f}%"
        for cid in ("C1", "C2"):
            c = run["comps"].get(cid)
            if c:
                rec[f"{cid}_diff"], rec[f"{cid}_p_holm"], rec[f"{cid}_a12"] = c["mean_diff"], c["p_holm"], c["a12"]
                line += f"\n    {cid} ({c['comparison']}): {c['mean_diff'] * 100:+.1f} pts, " \
                        f"Holm p = {c['p_holm']:.3g}, A12 = {c['a12']:.2f}"
        summary.append(rec)
        txt += [line, ""]

    # consistency of the advantage across models
    tests = []
    for other in [m for m in ("blind", "coverage") if m in modes and "mutation" in modes]:
        for a, b in combinations(runs, 2):
            adv_a = [a["rows"][t]["final_mutation"] - a["rows"][t][f"final_{other}"] for t in common]
            adv_b = [b["rows"][t]["final_mutation"] - b["rows"][t][f"final_{other}"] for t in common]
            if len(common) >= 5:
                c = compare(f"advantage over {other}: {a['model']} vs {b['model']}", adv_a, adv_b, a["model"], b["model"])
                tests.append(c)
    for c, p in zip(tests, holm([c["p"] for c in tests])):
        c["p_holm"] = p
        txt += [c["comparison"],
                f"    mean advantage {c['mean_a'] * 100:+.1f} vs {c['mean_b'] * 100:+.1f} pts; "
                f"difference {c['mean_diff'] * 100:+.1f} (95% CI {c['ci95_low'] * 100:+.1f} to {c['ci95_high'] * 100:+.1f}); "
                f"Wilcoxon p = {c['p']:.3g}, Holm p = {c['p_holm']:.3g}", ""]
    txt.append("A non-significant difference in advantage means the effect of mutation feedback is consistent "
               "across models (absence of evidence, not proof of equality: report the CI).")
    (out / "models_summary.txt").write_text("\n".join(txt) + "\n", encoding="utf-8")
    with (out / "models_summary.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(dict.fromkeys(k for s in summary for k in s)), restval="")
        w.writeheader()
        w.writerows(summary)

    lines = [r"\begin{tabular}{l" + "r" * (1 + len(modes)) + "}", r"\toprule",
             r"\textbf{Model} & \textbf{Iter.\,0} & " + " & ".join(rf"\textbf{{{m.capitalize()}}}" for m in modes)
             + r" \\", r"\midrule"]
    for s in summary:
        lines.append(s["model"].replace("_", r"\_") + f" & {s['initial'] * 100:.1f} & "
                     + " & ".join(f"{s[f'final_{m}'] * 100:.1f}" for m in modes) + r" \\")
    lines += [r"\bottomrule", r"\end{tabular}"]
    (out / "models_table.tex").write_text("% Mean mutation score (%) over common targets.\n" + "\n".join(lines) + "\n",
                                          encoding="utf-8")

    try:
        from src.figures import MODE_COLOR, MODE_LABEL, GRAY, INK2, SINGLE, plt
    except ImportError:
        print("\n".join(txt))
        print(f"\n(matplotlib missing: no figures)  Output: {out}")
        return
    groups = [("initial", "Iteration 0", GRAY)] + [(f"final_{m}", MODE_LABEL[m], MODE_COLOR[m]) for m in modes]
    fig, ax = plt.subplots(figsize=(SINGLE, 2.4))
    width = 0.8 / len(groups)
    for gi, (key, label, color) in enumerate(groups):
        xs, ys, lo, hi = [], [], [], []
        for ri, run in enumerate(runs):
            vals = [run["rows"][t][key] * 100 for t in common]
            m = mean(vals)
            l, h = bootstrap_ci(vals, resamples=2000)
            xs.append(ri - 0.4 + width * (gi + 0.5))
            ys.append(m)
            lo.append(m - l)
            hi.append(h - m)
        ax.bar(xs, ys, width=width * 0.9, color=color, label=label, zorder=3)
        ax.errorbar(xs, ys, yerr=[lo, hi], fmt="none", ecolor=INK2, elinewidth=0.8, capsize=2, zorder=4)
    ax.set_xticks(range(len(runs)), [r["model"].split(":", 1)[-1] for r in runs])
    lowest = min(min(run["rows"][t][k] for t in common for k, _, _ in groups) for run in runs) * 100
    ax.set_ylim(max(0, (lowest // 10) * 10 - 10), 100)
    ax.set_ylabel("Mean mutation score (%)")
    ax.grid(axis="x", visible=False)
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=2, fontsize=6.5)
    fig.tight_layout()
    fig.savefig(out / "fig_models.pdf")
    fig.savefig(out / "fig_models.png", dpi=220)
    plt.close(fig)

    others = [m for m in ("blind", "coverage") if m in modes and "mutation" in modes]
    if others:
        fig, axes = plt.subplots(1, len(others), figsize=(SINGLE * len(others), 2.4), squeeze=False, sharey=True)
        for ax, other in zip(axes[0], others):
            data = [[(run["rows"][t]["final_mutation"] - run["rows"][t][f"final_{other}"]) * 100 for t in common]
                    for run in runs]
            ax.axhline(0, color=GRAY, lw=0.8)
            bp = ax.boxplot(data, widths=0.5, showfliers=False, patch_artist=True,
                            medianprops=dict(color="black", lw=1.1))
            for b in bp["boxes"]:
                b.set(facecolor=MODE_COLOR["mutation"], alpha=0.25, edgecolor=MODE_COLOR["mutation"])
            for i, d in enumerate(data, 1):
                ax.scatter([i] * len(d), d, s=6, color=MODE_COLOR["mutation"], alpha=0.6, zorder=3)
            ax.set_xticks(range(1, len(runs) + 1), [r["model"].split(":", 1)[-1] for r in runs])
            ax.set_title(f"Mutation minus {other} feedback", fontsize=7.5)
            ax.grid(axis="x", visible=False)
        axes[0][0].set_ylabel("Advantage per target (pts)")
        fig.tight_layout()
        fig.savefig(out / "fig_advantage.pdf")
        fig.savefig(out / "fig_advantage.png", dpi=220)
        plt.close(fig)
    print("\n".join(txt))
    print(f"\nOutput: {out}")


if __name__ == "__main__":
    main()
