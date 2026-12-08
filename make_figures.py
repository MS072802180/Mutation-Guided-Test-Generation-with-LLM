"""
Rebuild figures, tables and statistics for a finished run (no LLM calls), and
optionally export them into the LaTeX paper.

  python make_figures.py                                   latest run
  python make_figures.py results\\20261111_234144           a specific run
  python make_figures.py results\\20261111_234144 --export main
        also writes paper/results/main/ (figures, tables, number macros);
        see paper/results/main/LABELS.txt for what to cite
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
try:
    from src.figures import make_all
except ImportError:
    sys.exit("matplotlib is not installed. Run:  python -m pip install matplotlib")
from src.paths import RESULTS_DIR  # noqa: E402

p = argparse.ArgumentParser()
p.add_argument("run", nargs="?", help="run folder or run id (default: latest)")
p.add_argument("--export", metavar="NAME", help="export to paper/results/NAME (letters only, e.g. main)")
p.add_argument("--slides", action="store_true", help="also render slide versions (16:9, large fonts, PNG)")
a = p.parse_args()

run = None
if a.run:
    run = Path(a.run)
    if not (run / "summary.json").exists():
        run = RESULTS_DIR / Path(a.run).name
run_dir = make_all(run)
if a.slides:
    from src.figures import make_slides
    print(f"Slide figures: {make_slides(run_dir)}")
print(f"Figures: {run_dir / 'figures'}")
print(f"Statistics: {run_dir / 'stats_summary.txt'}")
print(f"All-in-one PDF: {run_dir / 'report.pdf'}")
if a.export:
    from src.latex_export import export
    out = export(run_dir, a.export)
    print(f"\nExported for LaTeX: {out}\nSee {out / 'LABELS.txt'} for the labels and number macros to cite.")
