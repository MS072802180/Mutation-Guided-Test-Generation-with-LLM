"""Original HumanEval tests for HumanEval/83 (OpenAI, MIT License), wrapped for pytest."""
from he083_starts_one_ends import *  # noqa: F401,F403  (some checks use helper functions)
from he083_starts_one_ends import starts_one_ends as candidate

def check(candidate):

    # Check some simple cases
    assert True, "This prints if this assert fails 1 (good for debugging!)"
    assert candidate(1) == 1
    assert candidate(2) == 18
    assert candidate(3) == 180
    assert candidate(4) == 1800
    assert candidate(5) == 18000

    # Check some edge cases that are easy to work out by hand.
    assert True, "This prints if this assert fails 2 (also good for debugging!)"



def test_humaneval_check():
    check(candidate)
