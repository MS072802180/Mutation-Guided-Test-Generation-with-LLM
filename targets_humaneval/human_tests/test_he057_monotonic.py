"""Original HumanEval tests for HumanEval/57 (OpenAI, MIT License), wrapped for pytest."""
from he057_monotonic import *  # noqa: F401,F403  (some checks use helper functions)
from he057_monotonic import monotonic as candidate



METADATA = {}


def check(candidate):
    assert candidate([1, 2, 4, 10]) == True
    assert candidate([1, 2, 4, 20]) == True
    assert candidate([1, 20, 4, 10]) == False
    assert candidate([4, 1, 0, -10]) == True
    assert candidate([4, 1, 1, 0]) == True
    assert candidate([1, 2, 3, 2, 5, 60]) == False
    assert candidate([1, 2, 3, 4, 5, 60]) == True
    assert candidate([9, 9, 9, 9]) == True



def test_humaneval_check():
    check(candidate)
