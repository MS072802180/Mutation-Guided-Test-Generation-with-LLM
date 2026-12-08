"""Original HumanEval tests for HumanEval/35 (OpenAI, MIT License), wrapped for pytest."""
from he035_max_element import *  # noqa: F401,F403  (some checks use helper functions)
from he035_max_element import max_element as candidate



METADATA = {}


def check(candidate):
    assert candidate([1, 2, 3]) == 3
    assert candidate([5, 3, -5, 2, -3, 3, 9, 0, 124, 1, -10]) == 124


def test_humaneval_check():
    check(candidate)
