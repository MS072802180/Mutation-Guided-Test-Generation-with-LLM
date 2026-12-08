"""Original HumanEval tests for HumanEval/34, applied to the renamed variant."""
from hr034_renamed import *  # noqa: F401,F403
from hr034_renamed import solve as candidate



METADATA = {}


def check(candidate):
    assert candidate([5, 3, 5, 2, 3, 3, 9, 0, 123]) == [0, 2, 3, 5, 9, 123]



def test_humaneval_check():
    check(candidate)
