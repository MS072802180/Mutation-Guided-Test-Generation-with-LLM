"""Original HumanEval tests for HumanEval/150 (OpenAI, MIT License), wrapped for pytest."""
from he150_x_or_y import *  # noqa: F401,F403  (some checks use helper functions)
from he150_x_or_y import x_or_y as candidate

def check(candidate):

    # Check some simple cases
    assert candidate(7, 34, 12) == 34
    assert candidate(15, 8, 5) == 5
    assert candidate(3, 33, 5212) == 33
    assert candidate(1259, 3, 52) == 3
    assert candidate(7919, -1, 12) == -1
    assert candidate(3609, 1245, 583) == 583
    assert candidate(91, 56, 129) == 129
    assert candidate(6, 34, 1234) == 1234
    

    # Check some edge cases that are easy to work out by hand.
    assert candidate(1, 2, 0) == 0
    assert candidate(2, 2, 0) == 2



def test_humaneval_check():
    check(candidate)
