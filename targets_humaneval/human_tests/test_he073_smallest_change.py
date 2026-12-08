"""Original HumanEval tests for HumanEval/73 (OpenAI, MIT License), wrapped for pytest."""
from he073_smallest_change import *  # noqa: F401,F403  (some checks use helper functions)
from he073_smallest_change import smallest_change as candidate

def check(candidate):

    # Check some simple cases
    assert candidate([1,2,3,5,4,7,9,6]) == 4
    assert candidate([1, 2, 3, 4, 3, 2, 2]) == 1
    assert candidate([1, 4, 2]) == 1
    assert candidate([1, 4, 4, 2]) == 1

    # Check some edge cases that are easy to work out by hand.
    assert candidate([1, 2, 3, 2, 1]) == 0
    assert candidate([3, 1, 1, 3]) == 0
    assert candidate([1]) == 0
    assert candidate([0, 1]) == 1



def test_humaneval_check():
    check(candidate)
