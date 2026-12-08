"""Original HumanEval tests for HumanEval/58 (OpenAI, MIT License), wrapped for pytest."""
from he058_common import *  # noqa: F401,F403  (some checks use helper functions)
from he058_common import common as candidate



METADATA = {}


def check(candidate):
    assert candidate([1, 4, 3, 34, 653, 2, 5], [5, 7, 1, 5, 9, 653, 121]) == [1, 5, 653]
    assert candidate([5, 3, 2, 8], [3, 2]) == [2, 3]
    assert candidate([4, 3, 2, 8], [3, 2, 4]) == [2, 3, 4]
    assert candidate([4, 3, 2, 8], []) == []



def test_humaneval_check():
    check(candidate)
