"""Original HumanEval tests for HumanEval/137 (OpenAI, MIT License), wrapped for pytest."""
from he137_compare_one import *  # noqa: F401,F403  (some checks use helper functions)
from he137_compare_one import compare_one as candidate

def check(candidate):

    # Check some simple cases
    assert candidate(1, 2) == 2
    assert candidate(1, 2.5) == 2.5
    assert candidate(2, 3) == 3
    assert candidate(5, 6) == 6
    assert candidate(1, "2,3") == "2,3"
    assert candidate("5,1", "6") == "6"
    assert candidate("1", "2") == "2"
    assert candidate("1", 1) == None

    # Check some edge cases that are easy to work out by hand.
    assert True



def test_humaneval_check():
    check(candidate)
