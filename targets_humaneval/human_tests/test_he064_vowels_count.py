"""Original HumanEval tests for HumanEval/64 (OpenAI, MIT License), wrapped for pytest."""
from he064_vowels_count import *  # noqa: F401,F403  (some checks use helper functions)
from he064_vowels_count import vowels_count as candidate

def check(candidate):

    # Check some simple cases
    assert candidate("abcde") == 2, "Test 1"
    assert candidate("Alone") == 3, "Test 2"
    assert candidate("key") == 2, "Test 3"
    assert candidate("bye") == 1, "Test 4"
    assert candidate("keY") == 2, "Test 5"
    assert candidate("bYe") == 1, "Test 6"
    assert candidate("ACEDY") == 3, "Test 7"

    # Check some edge cases that are easy to work out by hand.
    assert True, "This prints if this assert fails 2 (also good for debugging!)"



def test_humaneval_check():
    check(candidate)
