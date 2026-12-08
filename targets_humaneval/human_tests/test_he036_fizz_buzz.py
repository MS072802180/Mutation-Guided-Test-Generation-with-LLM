"""Original HumanEval tests for HumanEval/36 (OpenAI, MIT License), wrapped for pytest."""
from he036_fizz_buzz import *  # noqa: F401,F403  (some checks use helper functions)
from he036_fizz_buzz import fizz_buzz as candidate



METADATA = {}


def check(candidate):
    assert candidate(50) == 0
    assert candidate(78) == 2
    assert candidate(79) == 3
    assert candidate(100) == 3
    assert candidate(200) == 6
    assert candidate(4000) == 192
    assert candidate(10000) == 639
    assert candidate(100000) == 8026



def test_humaneval_check():
    check(candidate)
