"""Original HumanEval tests for HumanEval/155 (OpenAI, MIT License), wrapped for pytest."""
from he155_even_odd_count import *  # noqa: F401,F403  (some checks use helper functions)
from he155_even_odd_count import even_odd_count as candidate

def check(candidate):

    # Check some simple cases
    assert candidate(7) == (0, 1)
    assert candidate(-78) == (1, 1)
    assert candidate(3452) == (2, 2)
    assert candidate(346211) == (3, 3)
    assert candidate(-345821) == (3, 3)
    assert candidate(-2) == (1, 0)
    assert candidate(-45347) == (2, 3)
    assert candidate(0) == (1, 0)


    # Check some edge cases that are easy to work out by hand.
    assert True



def test_humaneval_check():
    check(candidate)
