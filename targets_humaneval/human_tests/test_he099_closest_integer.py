"""Original HumanEval tests for HumanEval/99 (OpenAI, MIT License), wrapped for pytest."""
from he099_closest_integer import *  # noqa: F401,F403  (some checks use helper functions)
from he099_closest_integer import closest_integer as candidate

def check(candidate):

    # Check some simple cases
    assert candidate("10") == 10, "Test 1"
    assert candidate("14.5") == 15, "Test 2"
    assert candidate("-15.5") == -16, "Test 3"
    assert candidate("15.3") == 15, "Test 3"

    # Check some edge cases that are easy to work out by hand.
    assert candidate("0") == 0, "Test 0"



def test_humaneval_check():
    check(candidate)
