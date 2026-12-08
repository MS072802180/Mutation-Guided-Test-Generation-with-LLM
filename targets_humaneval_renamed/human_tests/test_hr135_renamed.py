"""Original HumanEval tests for HumanEval/135, applied to the renamed variant."""
from hr135_renamed import *  # noqa: F401,F403
from hr135_renamed import solve as candidate

def check(candidate):

    # Check some simple cases
    assert candidate([1,2,4,3,5])==3
    assert candidate([1,2,4,5])==-1
    assert candidate([1,4,2,5,6,7,8,9,10])==2
    assert candidate([4,8,5,7,3])==4

    # Check some edge cases that are easy to work out by hand.
    assert candidate([])==-1



def test_humaneval_check():
    check(candidate)
