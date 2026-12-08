"""Original HumanEval tests for HumanEval/55 (OpenAI, MIT License), wrapped for pytest."""
from he055_fib import *  # noqa: F401,F403  (some checks use helper functions)
from he055_fib import fib as candidate



METADATA = {}


def check(candidate):
    assert candidate(10) == 55
    assert candidate(1) == 1
    assert candidate(8) == 21
    assert candidate(11) == 89
    assert candidate(12) == 144



def test_humaneval_check():
    check(candidate)
