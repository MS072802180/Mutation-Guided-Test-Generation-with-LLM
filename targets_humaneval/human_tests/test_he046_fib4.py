"""Original HumanEval tests for HumanEval/46 (OpenAI, MIT License), wrapped for pytest."""
from he046_fib4 import *  # noqa: F401,F403  (some checks use helper functions)
from he046_fib4 import fib4 as candidate



METADATA = {}


def check(candidate):
    assert candidate(5) == 4
    assert candidate(8) == 28
    assert candidate(10) == 104
    assert candidate(12) == 386



def test_humaneval_check():
    check(candidate)
