"""Checks of the framework itself. Run with:  python -m pytest"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src.mutator import generate_mutants  # noqa: E402
from src.mutation_runner import analyze  # noqa: E402
from src.suite_manager import extract_code, fix_imports, merge_and_validate  # noqa: E402

TRIANGLE = ROOT / "targets" / "triangle.py"
SCIPY_P_SMALL, SCIPY_W_SMALL = 0.01171875, 1.5
SCIPY_P_30, SCIPY_W_30 = 0.0012321043759584427, 81.0


def test_every_target_produces_compilable_mutants():
    for target in (ROOT / "targets").glob("*.py"):
        mutants = generate_mutants(target.read_text())
        assert mutants, target.name
        for m in mutants:
            compile(m.source, m.id.__str__(), "exec")


def test_handwritten_suite_scores_and_diagnoses():
    suite = (ROOT / "examples" / "test_triangle_handwritten.py").read_text()
    report = analyze(TRIANGLE, suite)
    assert 0 < report.score < 1
    assert report.diagnosis_counts()["reached_not_infected"] > 0


def test_failing_tests_are_removed():
    reply = ("```python\nfrom targets.triangle import classify_triangle\n"
             "def test_ok():\n    assert classify_triangle(3, 3, 3) == 'equilateral'\n"
             "def test_wrong():\n    assert classify_triangle(1, 2, 3) == 'scalene'\n```")
    result = merge_and_validate(TRIANGLE, "", reply, tag="it0")
    assert result.accepted and "test_wrong" not in result.source
    assert result.removed_failing == ["test_wrong"]


def test_code_extraction_and_import_fix():
    assert extract_code("text\n```python\nx = 1\n```\nmore") == "x = 1"
    assert fix_imports("from targets.triangle import f", "triangle") == "from triangle import f"


def test_wilcoxon_matches_scipy_reference_values():
    """Reference p-values computed with scipy.stats.wilcoxon 1.18 (defaults)."""
    import random
    from src.stats import wilcoxon
    a = [0.9, 0.95, 0.8, 1.0, 0.85, 0.92, 0.88, 0.97, 0.91, 0.83]
    b = [0.85, 0.95, 0.78, 0.9, 0.86, 0.9, 0.8, 0.93, 0.9, 0.8]
    res = wilcoxon(a, b)                       # zero difference + tiny n -> exact
    assert abs(res["p"] - SCIPY_P_SMALL) < 1e-9 and res["statistic"] == SCIPY_W_SMALL
    r = random.Random(9)
    x = [r.random() for _ in range(30)]
    y = [v + r.gauss(.05, .1) for v in x]
    res = wilcoxon(x, y)                       # no ties, n = 30 -> exact
    assert abs(res["p"] - SCIPY_P_30) < 1e-9 and res["statistic"] == SCIPY_W_30


def test_all_targets_are_available():
    from src.mutator import generate_mutants as gm
    custom = list((ROOT / "targets").glob("*.py"))
    humaneval = list((ROOT / "targets_humaneval").glob("he*.py"))
    assert len(custom) == 8 and len(humaneval) == 164
    assert all(gm(p.read_text()) for p in humaneval[:20])


def test_coverage_measurement():
    from src.coverage_runner import measure_coverage
    suite = (ROOT / "examples" / "test_triangle_handwritten.py").read_text()
    cov = measure_coverage(TRIANGLE, suite)
    assert 0 < cov.line_coverage < 1 and 0 < cov.branch_coverage < 1
    assert any(u["line"] == 14 for u in cov.uncovered_lines)


def test_renamed_twins_match_originals():
    from src.mutator import generate_mutants as gm
    ren = sorted((ROOT / "targets_humaneval_renamed").glob("hr*.py"))
    assert len(ren) == 163
    orig = ROOT / "targets_humaneval" / "he025_factorize.py"
    twin = ROOT / "targets_humaneval_renamed" / "hr025_renamed.py"
    assert "def solve(" in twin.read_text()
    assert len(gm(orig.read_text())) == len(gm(twin.read_text()))


def test_spearman_and_holm():
    from src.stats import holm, spearman
    assert abs(spearman([1, 2, 3, 4], [10, 20, 30, 40]) - 1) < 1e-12
    assert holm([0.01, 0.04, 0.03, 0.2]) == [0.04, 0.09, 0.09, 0.2]
