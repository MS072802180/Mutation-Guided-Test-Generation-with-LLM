"""Original HumanEval tests for HumanEval/63 (OpenAI, MIT License), wrapped for pytest."""
from he063_fibfib import *  # noqa: F401,F403  (some checks use helper functions)
from he063_fibfib import fibfib as candidate



METADATA = {}


def check(candidate):
    assert candidate(2) == 1
    assert candidate(1) == 0
    assert candidate(5) == 4
    assert candidate(8) == 24
    assert candidate(10) == 81
    assert candidate(12) == 274
    assert candidate(14) == 927



def test_humaneval_check():
    check(candidate)
