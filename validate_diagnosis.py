"""
Validate the automatic survivor diagnosis against your own manual labels.

Step 1: export a sample of surviving mutants to label
    python validate_diagnosis.py export                 latest run, 60 mutants
    python validate_diagnosis.py export --run 20261112_101500 --n 80

    -> results/<run_id>/validation_sheet.csv  (open it in Excel)
       results/<run_id>/validation_instructions.txt

Step 2: for each row, run   python validate_diagnosis.py show <row>   to see the
mutated line in context and the tests, then fill in the `your_label` column for each row (and `equivalent` if you can
tell). Save as CSV (keep the file name).

Step 3: score the agreement
    python validate_diagnosis.py score                  latest run

    -> results/<run_id>/validation_results.txt: accuracy, Cohen's kappa, confusion
       matrix, per-category precision/recall, and the share of equivalent mutants
       among survivors (with a 95% Wilson interval).
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from src.paths import RESULTS_DIR  # noqa: E402
from src.analysis import job_files, load_run  # noqa: E402

CATEGORIES = ["not_reached", "reached_not_infected", "infected_not_detected", "reached_unmeasured"]
INSTRUCTIONS = """How to label the validation sheet
==================================

Each row is a mutant that SURVIVED the final test suite of one run. Open the
target file (column target_file) and the final test suite (column suite_file).
Look at the mutated line and decide which statement is true:

  not_reached            No test ever executes this line.
  reached_not_infected   Some test executes the line, but for every input the tests
                         use, the original and the mutated expression give the SAME
                         value (e.g. no test uses the boundary value).
  infected_not_detected  Some test makes the mutated expression give a DIFFERENT
                         value, but no assertion notices (the wrong value never
                         reaches a checked output, or the assertion is too weak).
  reached_unmeasured     Use only if you cannot decide between the two
                         "reached" labels.

Shortcut: python validate_diagnosis.py show <row>  prints the mutated line in
context and the tests of that row, so you do not need to open the files.

Write your answer in `your_label` (copy the exact word). Do not look at the
`tool_label` column first if you want an unbiased check: hide it in Excel.

Column `equivalent`: write YES if NO possible test could ever kill this mutant
(it behaves identically to the original for every input), NO if some test
could kill it, or leave it blank if unsure.

Save the file as CSV with the same name, then run:
    python validate_diagnosis.py score
"""


def latest_run() -> Path:
    runs = [p for p in RESULTS_DIR.iterdir() if p.is_dir() and (p / "summary.json").exists()]
    if not runs:
        sys.exit("No runs found in results/.")
    return max(runs, key=lambda p: p.stat().st_mtime)


def export(run_dir: Path, n: int, seed: int) -> None:
    config, results, _ = load_run(run_dir)
    pool = defaultdict(list)
    for r in results:
        files = job_files(r, run_dir.name)
        out = files[-1].parent if files else None
        if not files:
            continue
        final = files[-1]
        it = final.stem[13:]
        suite_file = out / f"test_{r['target']}_iter{it}.py"
        for sv in json.loads(final.read_text(encoding="utf-8"))["survivors"]:
            if sv.get("diagnosis") in CATEGORIES:
                pool[sv["diagnosis"]].append({
                    "target": r["target"], "mode": r["mode"], "repeat": r.get("repeat", 1),
                    "mutant_id": sv["id"], "line": sv["line"], "operator": sv["operator"],
                    "original_line": sv["original_line"], "change": sv["description"],
                    "tool_label": sv["diagnosis"],
                    "target_file": r.get("target_path", ""), "suite_file": str(suite_file)})
    if not pool:
        sys.exit("No diagnosed survivors found in this run.")
    rng = random.Random(seed)
    # One row per distinct mutant (target + mutant id): the same mutant surviving in
    # several modes/repeats would otherwise be labeled many times over. Within each
    # category, rotate across target programs so the sample covers many programs.
    for cat, items in pool.items():
        rng.shuffle(items)
        seen, by_target = set(), defaultdict(list)
        for it in items:
            key = (it["target"], it["mutant_id"])
            if key not in seen:
                seen.add(key)
                by_target[it["target"]].append(it)
        order = sorted(by_target, key=lambda t: rng.random())
        rotated = []
        while any(by_target[t] for t in order):
            for t in order:
                if by_target[t]:
                    rotated.append(by_target[t].pop(0))
        pool[cat] = rotated[::-1]          # pop() below takes from the end
    rows, cats, taken = [], [c for c in CATEGORIES if pool[c]], set()
    while len(rows) < n and any(pool[c] for c in cats):
        for c in cats:
            while pool[c] and len(rows) < n:
                item = pool[c].pop()
                if (item["target"], item["mutant_id"]) not in taken:
                    taken.add((item["target"], item["mutant_id"]))
                    rows.append(item)
                    break
    rng.shuffle(rows)
    sheet = run_dir / "validation_sheet.csv"
    fields = ["row", "target", "mode", "repeat", "mutant_id", "line", "operator", "original_line", "change",
              "target_file", "suite_file", "your_label", "equivalent", "notes", "tool_label"]
    with sheet.open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for i, r in enumerate(rows, 1):
            w.writerow({"row": i, **r, "your_label": "", "equivalent": "", "notes": ""})
    (run_dir / "validation_instructions.txt").write_text(INSTRUCTIONS, encoding="utf-8")
    counts = Counter(r["tool_label"] for r in rows)
    print(f"Wrote {len(rows)} mutants to {sheet}\n  by tool label: {dict(counts)}\n"
          f"Instructions: {run_dir / 'validation_instructions.txt'}")


def show(run_dir: Path, row_no: int) -> None:
    """Print what is needed to label one row: the mutated line in context and the
    tests that call the code."""
    sheet = run_dir / "validation_sheet.csv"
    with sheet.open(encoding="utf-8-sig") as f:
        rows = {r["row"]: r for r in csv.DictReader(f)}
    r = rows.get(str(row_no))
    if not r:
        sys.exit(f"Row {row_no} not found in {sheet}")
    target, suite = Path(r["target_file"]), Path(r["suite_file"])
    line = int(r["line"])
    print(f"Row {row_no}: {r['target']}  ({r['mode']}, repeat {r['repeat']})   operator {r['operator']}")
    print(f"Mutation on line {line}: {r['change']}\n")
    if target.exists():
        src = target.read_text(encoding="utf-8").splitlines()
        print(f"--- {target.name} (lines {max(1, line - 8)}-{min(len(src), line + 6)}) ---")
        for i in range(max(1, line - 8), min(len(src), line + 6) + 1):
            mark = ">>" if i == line else "  "
            print(f"{mark} {i:>3} | {src[i - 1]}")
    else:
        print(f"(target file not found: {target})")
    if suite.exists():
        tests = suite.read_text(encoding="utf-8").splitlines()
        calls = [t for t in tests if t.strip().startswith(("assert", "with pytest.raises")) or "(" in t and "def test" in t]
        print(f"\n--- tests in {suite.name}: {sum(1 for t in tests if t.strip().startswith('def test'))} test functions; "
              f"assertions and test names below ---")
        for t in calls[:60]:
            print("   " + t.rstrip())
        if len(calls) > 60:
            print(f"   ... ({len(calls) - 60} more lines; open the file for the rest)")
    else:
        print(f"(suite file not found: {suite})")
    print("\nLabel: not_reached / reached_not_infected / infected_not_detected / reached_unmeasured;"
          " equivalent: YES / NO / blank")


def _kappa(pairs, labels):
    n = len(pairs)
    po = sum(a == b for a, b in pairs) / n
    ca, cb = Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    pe = sum(ca[l] * cb[l] for l in labels) / (n * n)
    return (po - pe) / (1 - pe) if pe < 1 else 1.0


def _wilson(k, n, z=1.96):
    if n == 0:
        return (float("nan"), float("nan"))
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return c - h, c + h


DEFINITE = ["not_reached", "reached_not_infected", "infected_not_detected"]


def score(run_dir: Path) -> None:
    """Agreement between the tool and the manual labels.

    The tool's 'reached_unmeasured' means "reached; infection not measured", so
    it cannot match a definite manual label. It is therefore scored separately:
      1. exact agreement and Cohen's kappa on rows with a definite tool verdict;
      2. reach agreement (reached vs. not reached) on all rows;
      3. what the manual labels say about the 'unmeasured' rows.
    """
    sheet = run_dir / "validation_sheet.csv"
    if not sheet.exists():
        sys.exit(f"{sheet} not found. Run: python validate_diagnosis.py export")
    with sheet.open(encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    labeled = [(r["tool_label"].strip(), r["your_label"].strip().lower(), r) for r in rows
                if r["your_label"].strip().lower() in CATEGORIES]
    bad = [r["row"] for r in rows if r["your_label"].strip() and r["your_label"].strip().lower() not in CATEGORIES]
    if not labeled:
        sys.exit("No labeled rows yet (fill the your_label column).")
    definite = [(t, h) for t, h, _ in labeled if t in DEFINITE and h in DEFINITE]
    labels = [l for l in DEFINITE if any(l in p for p in definite)]
    lines = [f"Diagnosis validation for run {run_dir.name}",
             f"Labeled rows: {len(labeled)} of {len(rows)}"
             + (f"   (unrecognized labels in rows {', '.join(bad)})" if bad else ""), ""]
    acc = kappa = float("nan")
    if definite:
        acc = sum(a == b for a, b in definite) / len(definite)
        kappa = _kappa(definite, labels)
        strength = ("poor" if kappa < 0.2 else "fair" if kappa < 0.4 else "moderate" if kappa < 0.6
                    else "substantial" if kappa < 0.8 else "almost perfect")
        lines += [f"1. Rows with a definite tool verdict: n = {len(definite)}",
                  f"   Agreement {acc:.1%}; Cohen's kappa {kappa:.2f} ({strength}, Landis & Koch)",
                  "   Confusion matrix (rows = tool, columns = manual):",
                  "   " + " " * 24 + "".join(f"{l[:13]:>15}" for l in labels)]
        for t in labels:
            lines.append(f"   {t:<24}" + "".join(f"{sum(1 for a, b in definite if a == t and b == h):>15}" for h in labels))
        for l in labels:
            tp = sum(1 for a, b in definite if a == l == b)
            pa, pb = sum(1 for a, _ in definite if a == l), sum(1 for _, b in definite if b == l)
            lines.append(f"   {l:<24} precision {tp}/{pa}   recall {tp}/{pb}")
        dis = [r["row"] for t, h, r in labeled if t in DEFINITE and h in DEFINITE and t != h]
        if dis:
            lines.append(f"   Disagreements in rows: {', '.join(dis)}")
    reach = [((t != "not_reached"), (h != "not_reached")) for t, h, _ in labeled]
    lines += ["", f"2. Reach agreement (all labeled rows): {sum(a == b for a, b in reach)}/{len(reach)}"]
    um = Counter(h for t, h, _ in labeled if t == "reached_unmeasured")
    if um:
        lines += ["", f"3. Rows the tool marked 'reached_unmeasured' (n = {sum(um.values())}), manual labels: "
                  + ", ".join(f"{k} {v}" for k, v in um.most_common())]
    eq = [r["equivalent"].strip().upper() for r in rows if r["equivalent"].strip().upper() in ("YES", "NO")]
    if eq:
        k = eq.count("YES")
        lo, hi = _wilson(k, len(eq))
        lines += ["", f"Equivalent mutants among labeled survivors: {k}/{len(eq)} = {k / len(eq):.0%} "
                      f"(95% Wilson CI {lo:.0%} to {hi:.0%})"]
    try:   # confusion-matrix figure for the paper and slides
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        if definite:
            short = {"not_reached": "Not reached", "reached_not_infected": "Not infected",
                     "infected_not_detected": "Not detected"}
            mat = [[sum(1 for a, b in definite if a == t and b == h) for h in labels] for t in labels]
            fig, ax = plt.subplots(figsize=(3.5, 3.0))
            ax.imshow(mat, cmap="Blues")
            top = max(map(max, mat)) or 1
            for i, row in enumerate(mat):
                for j, v in enumerate(row):
                    ax.text(j, i, v, ha="center", va="center", fontsize=10,
                            color="white" if v > top * 0.6 else "#0b0b0b")
            ax.set_xticks(range(len(labels)), [short[l] for l in labels], rotation=25, ha="right", fontsize=7.5)
            ax.set_yticks(range(len(labels)), [short[l] for l in labels], fontsize=7.5)
            ax.set_xlabel("Manual label", fontsize=8)
            ax.set_ylabel("Tool diagnosis", fontsize=8)
            ax.set_title(f"Agreement {acc:.0%}, Cohen's kappa {kappa:.2f} (n = {len(definite)})", fontsize=8)
            fig.tight_layout()
            (run_dir / "figures").mkdir(exist_ok=True)
            fig.savefig(run_dir / "figures" / "validation_confusion.pdf")
            fig.savefig(run_dir / "figures" / "validation_confusion.png", dpi=220)
            plt.close(fig)
            lines.append("\nFigure: figures/validation_confusion.pdf (exported by: make_figures.py ... --export main)")
    except ImportError:
        pass
    out = run_dir / "validation_results.txt"
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    (run_dir / "validation_results.json").write_text(json.dumps({
        "n_labeled": len(labeled), "n_definite": len(definite), "agreement": acc, "kappa": kappa,
        "reach_agree": sum(a == b for a, b in reach), "n_reach": len(reach),
        "unmeasured": dict(um), "equivalent_yes": eq.count("YES") if eq else 0, "equivalent_n": len(eq)},
        indent=1), encoding="utf-8")
    print("\n".join(lines))
    print(f"\nSaved to {out}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("action", choices=["export", "score", "show"])
    p.add_argument("row", nargs="?", type=int, help="row number (for show)")
    p.add_argument("--run", help="run id in results/ (default: latest)")
    p.add_argument("--n", type=int, default=60, help="mutants to export (default 60)")
    p.add_argument("--seed", type=int, default=565)
    a = p.parse_args()
    run_dir = RESULTS_DIR / a.run if a.run else latest_run()
    if a.action == "export":
        export(run_dir, a.n, a.seed)
    elif a.action == "show":
        if a.row is None:
            sys.exit("Usage: python validate_diagnosis.py show <row> [--run RUN_ID]")
        show(run_dir, a.row)
    else:
        score(run_dir)


if __name__ == "__main__":
    main()
