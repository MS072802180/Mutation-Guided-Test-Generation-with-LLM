"""Original HumanEval tests for HumanEval/84 (OpenAI, MIT License), wrapped for pytest."""
from he084_solve import *  # noqa: F401,F403  (some checks use helper functions)
from he084_solve import solve as candidate

def check(candidate):

    # Check some simple cases
    assert True, "This prints if this assert fails 1 (good for debugging!)"
    assert candidate(1000) == "1", "Error"
    assert candidate(150) == "110", "Error"
    assert candidate(147) == "1100", "Error"

    # Check some edge cases that are easy to work out by hand.
    assert True, "This prints if this assert fails 2 (also good for debugging!)"
    assert candidate(333) == "1001", "Error"
    assert candidate(963) == "10010", "Error"



def test_humaneval_check():
    check(candidate)
