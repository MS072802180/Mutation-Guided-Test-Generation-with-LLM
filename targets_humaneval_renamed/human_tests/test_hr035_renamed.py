"""Original HumanEval tests for HumanEval/35, applied to the renamed variant."""
from hr035_renamed import *  # noqa: F401,F403
from hr035_renamed import solve as candidate



METADATA = {}


def check(candidate):
    assert candidate([1, 2, 3]) == 3
    assert candidate([5, 3, -5, 2, -3, 3, 9, 0, 124, 1, -10]) == 124


def test_humaneval_check():
    check(candidate)
