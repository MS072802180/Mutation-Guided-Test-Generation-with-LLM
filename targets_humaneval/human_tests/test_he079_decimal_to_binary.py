"""Original HumanEval tests for HumanEval/79 (OpenAI, MIT License), wrapped for pytest."""
from he079_decimal_to_binary import *  # noqa: F401,F403  (some checks use helper functions)
from he079_decimal_to_binary import decimal_to_binary as candidate

def check(candidate):

    # Check some simple cases
    assert candidate(0) == "db0db"
    assert candidate(32) == "db100000db"
    assert candidate(103) == "db1100111db"
    assert candidate(15) == "db1111db", "This prints if this assert fails 1 (good for debugging!)"

    # Check some edge cases that are easy to work out by hand.
    assert True, "This prints if this assert fails 2 (also good for debugging!)"



def test_humaneval_check():
    check(candidate)
