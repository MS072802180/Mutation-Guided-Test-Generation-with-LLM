"""Original HumanEval tests for HumanEval/30, applied to the renamed variant."""
from hr030_renamed import *  # noqa: F401,F403
from hr030_renamed import solve as candidate



METADATA = {}


def check(candidate):
    assert candidate([-1, -2, 4, 5, 6]) == [4, 5, 6]
    assert candidate([5, 3, -5, 2, 3, 3, 9, 0, 123, 1, -10]) == [5, 3, 2, 3, 3, 9, 123, 1]
    assert candidate([-1, -2]) == []
    assert candidate([]) == []



def test_humaneval_check():
    check(candidate)
