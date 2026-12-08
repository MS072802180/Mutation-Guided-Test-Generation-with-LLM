"""Original HumanEval tests for HumanEval/30 (OpenAI, MIT License), wrapped for pytest."""
from he030_get_positive import *  # noqa: F401,F403  (some checks use helper functions)
from he030_get_positive import get_positive as candidate



METADATA = {}


def check(candidate):
    assert candidate([-1, -2, 4, 5, 6]) == [4, 5, 6]
    assert candidate([5, 3, -5, 2, 3, 3, 9, 0, 123, 1, -10]) == [5, 3, 2, 3, 3, 9, 123, 1]
    assert candidate([-1, -2]) == []
    assert candidate([]) == []



def test_humaneval_check():
    check(candidate)
