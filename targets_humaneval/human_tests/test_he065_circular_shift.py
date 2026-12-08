"""Original HumanEval tests for HumanEval/65 (OpenAI, MIT License), wrapped for pytest."""
from he065_circular_shift import *  # noqa: F401,F403  (some checks use helper functions)
from he065_circular_shift import circular_shift as candidate

def check(candidate):

    # Check some simple cases
    assert candidate(100, 2) == "001"
    assert candidate(12, 2) == "12"
    assert candidate(97, 8) == "79"
    assert candidate(12, 1) == "21", "This prints if this assert fails 1 (good for debugging!)"

    # Check some edge cases that are easy to work out by hand.
    assert candidate(11, 101) == "11", "This prints if this assert fails 2 (also good for debugging!)"



def test_humaneval_check():
    check(candidate)
