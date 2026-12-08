"""Original HumanEval tests for HumanEval/72 (OpenAI, MIT License), wrapped for pytest."""
from he072_will_it_fly import *  # noqa: F401,F403  (some checks use helper functions)
from he072_will_it_fly import will_it_fly as candidate

def check(candidate):

    # Check some simple cases
    assert candidate([3, 2, 3], 9) is True
    assert candidate([1, 2], 5) is False
    assert candidate([3], 5) is True
    assert candidate([3, 2, 3], 1) is False


    # Check some edge cases that are easy to work out by hand.
    assert candidate([1, 2, 3], 6) is False
    assert candidate([5], 5) is True



def test_humaneval_check():
    check(candidate)
