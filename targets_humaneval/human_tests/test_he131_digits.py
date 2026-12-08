"""Original HumanEval tests for HumanEval/131 (OpenAI, MIT License), wrapped for pytest."""
from he131_digits import *  # noqa: F401,F403  (some checks use helper functions)
from he131_digits import digits as candidate

def check(candidate):

    # Check some simple cases
    assert candidate(5) == 5
    assert candidate(54) == 5
    assert candidate(120) ==1
    assert candidate(5014) == 5
    assert candidate(98765) == 315
    assert candidate(5576543) == 2625

    # Check some edge cases that are easy to work out by hand.
    assert candidate(2468) == 0



def test_humaneval_check():
    check(candidate)
