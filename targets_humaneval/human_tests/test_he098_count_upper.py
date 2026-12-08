"""Original HumanEval tests for HumanEval/98 (OpenAI, MIT License), wrapped for pytest."""
from he098_count_upper import *  # noqa: F401,F403  (some checks use helper functions)
from he098_count_upper import count_upper as candidate

def check(candidate):

    # Check some simple cases
    assert candidate('aBCdEf')  == 1
    assert candidate('abcdefg') == 0
    assert candidate('dBBE') == 0
    assert candidate('B')  == 0
    assert candidate('U')  == 1
    assert candidate('') == 0
    assert candidate('EEEE') == 2

    # Check some edge cases that are easy to work out by hand.
    assert True



def test_humaneval_check():
    check(candidate)
