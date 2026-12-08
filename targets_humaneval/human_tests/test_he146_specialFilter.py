"""Original HumanEval tests for HumanEval/146 (OpenAI, MIT License), wrapped for pytest."""
from he146_specialFilter import *  # noqa: F401,F403  (some checks use helper functions)
from he146_specialFilter import specialFilter as candidate

def check(candidate):

    # Check some simple cases
    assert candidate([5, -2, 1, -5]) == 0  
    assert candidate([15, -73, 14, -15]) == 1
    assert candidate([33, -2, -3, 45, 21, 109]) == 2
    assert candidate([43, -12, 93, 125, 121, 109]) == 4
    assert candidate([71, -2, -33, 75, 21, 19]) == 3


    # Check some edge cases that are easy to work out by hand.
    assert candidate([1]) == 0              
    assert candidate([]) == 0                   



def test_humaneval_check():
    check(candidate)
