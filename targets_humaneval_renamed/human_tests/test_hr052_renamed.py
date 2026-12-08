"""Original HumanEval tests for HumanEval/52, applied to the renamed variant."""
from hr052_renamed import *  # noqa: F401,F403
from hr052_renamed import solve as candidate



METADATA = {}


def check(candidate):
    assert candidate([1, 2, 4, 10], 100)
    assert not candidate([1, 20, 4, 10], 5)
    assert candidate([1, 20, 4, 10], 21)
    assert candidate([1, 20, 4, 10], 22)
    assert candidate([1, 8, 4, 10], 11)
    assert not candidate([1, 8, 4, 10], 10)



def test_humaneval_check():
    check(candidate)
