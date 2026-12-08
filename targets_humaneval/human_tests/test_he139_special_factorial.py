"""Original HumanEval tests for HumanEval/139 (OpenAI, MIT License), wrapped for pytest."""
from he139_special_factorial import *  # noqa: F401,F403  (some checks use helper functions)
from he139_special_factorial import special_factorial as candidate

def check(candidate):

    # Check some simple cases
    assert candidate(4) == 288, "Test 4"
    assert candidate(5) == 34560, "Test 5"
    assert candidate(7) == 125411328000, "Test 7"

    # Check some edge cases that are easy to work out by hand.
    assert candidate(1) == 1, "Test 1"



def test_humaneval_check():
    check(candidate)
