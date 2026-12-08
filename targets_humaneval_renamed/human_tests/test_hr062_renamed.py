"""Original HumanEval tests for HumanEval/62, applied to the renamed variant."""
from hr062_renamed import *  # noqa: F401,F403
from hr062_renamed import solve as candidate



METADATA = {}


def check(candidate):
    assert candidate([3, 1, 2, 4, 5]) == [1, 4, 12, 20]
    assert candidate([1, 2, 3]) == [2, 6]
    assert candidate([3, 2, 1]) == [2, 2]
    assert candidate([3, 2, 1, 0, 4]) == [2, 2, 0, 16]
    assert candidate([1]) == []



def test_humaneval_check():
    check(candidate)
