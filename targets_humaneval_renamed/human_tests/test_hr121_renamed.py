"""Original HumanEval tests for HumanEval/121, applied to the renamed variant."""
from hr121_renamed import *  # noqa: F401,F403
from hr121_renamed import solve as candidate

def check(candidate):

    # Check some simple cases
    assert candidate([5, 8, 7, 1])    == 12
    assert candidate([3, 3, 3, 3, 3]) == 9
    assert candidate([30, 13, 24, 321]) == 0
    assert candidate([5, 9]) == 5
    assert candidate([2, 4, 8]) == 0
    assert candidate([30, 13, 23, 32]) == 23
    assert candidate([3, 13, 2, 9]) == 3

    # Check some edge cases that are easy to work out by hand.



def test_humaneval_check():
    check(candidate)
