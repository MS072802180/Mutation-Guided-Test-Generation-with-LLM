"""Original HumanEval tests for HumanEval/160 (OpenAI, MIT License), wrapped for pytest."""
from he160_do_algebra import *  # noqa: F401,F403  (some checks use helper functions)
from he160_do_algebra import do_algebra as candidate

def check(candidate):

    # Check some simple cases
    assert candidate(['**', '*', '+'], [2, 3, 4, 5]) == 37
    assert candidate(['+', '*', '-'], [2, 3, 4, 5]) == 9
    assert candidate(['//', '*'], [7, 3, 4]) == 8, "This prints if this assert fails 1 (good for debugging!)"

    # Check some edge cases that are easy to work out by hand.
    assert True, "This prints if this assert fails 2 (also good for debugging!)"



def test_humaneval_check():
    check(candidate)
