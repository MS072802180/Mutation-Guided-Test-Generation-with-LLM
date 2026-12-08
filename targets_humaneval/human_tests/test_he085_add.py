"""Original HumanEval tests for HumanEval/85 (OpenAI, MIT License), wrapped for pytest."""
from he085_add import *  # noqa: F401,F403  (some checks use helper functions)
from he085_add import add as candidate

def check(candidate):

    # Check some simple cases
    assert candidate([4, 88]) == 88
    assert candidate([4, 5, 6, 7, 2, 122]) == 122
    assert candidate([4, 0, 6, 7]) == 0
    assert candidate([4, 4, 6, 8]) == 12

    # Check some edge cases that are easy to work out by hand.
    


def test_humaneval_check():
    check(candidate)
