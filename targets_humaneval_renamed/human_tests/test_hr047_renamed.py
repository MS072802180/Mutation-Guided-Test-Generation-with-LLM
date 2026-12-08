"""Original HumanEval tests for HumanEval/47, applied to the renamed variant."""
from hr047_renamed import *  # noqa: F401,F403
from hr047_renamed import solve as candidate



METADATA = {}


def check(candidate):
    assert candidate([3, 1, 2, 4, 5]) == 3
    assert candidate([-10, 4, 6, 1000, 10, 20]) == 8.0
    assert candidate([5]) == 5
    assert candidate([6, 5]) == 5.5
    assert candidate([8, 1, 3, 9, 9, 2, 7]) == 7 



def test_humaneval_check():
    check(candidate)
