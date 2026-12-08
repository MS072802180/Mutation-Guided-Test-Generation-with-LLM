"""Original HumanEval tests for HumanEval/47 (OpenAI, MIT License), wrapped for pytest."""
from he047_median import *  # noqa: F401,F403  (some checks use helper functions)
from he047_median import median as candidate



METADATA = {}


def check(candidate):
    assert candidate([3, 1, 2, 4, 5]) == 3
    assert candidate([-10, 4, 6, 1000, 10, 20]) == 8.0
    assert candidate([5]) == 5
    assert candidate([6, 5]) == 5.5
    assert candidate([8, 1, 3, 9, 9, 2, 7]) == 7 



def test_humaneval_check():
    check(candidate)
