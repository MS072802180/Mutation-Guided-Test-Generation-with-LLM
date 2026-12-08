"""Original HumanEval tests for HumanEval/60 (OpenAI, MIT License), wrapped for pytest."""
from he060_sum_to_n import *  # noqa: F401,F403  (some checks use helper functions)
from he060_sum_to_n import sum_to_n as candidate



METADATA = {}


def check(candidate):
    assert candidate(1) == 1
    assert candidate(6) == 21
    assert candidate(11) == 66
    assert candidate(30) == 465
    assert candidate(100) == 5050



def test_humaneval_check():
    check(candidate)
