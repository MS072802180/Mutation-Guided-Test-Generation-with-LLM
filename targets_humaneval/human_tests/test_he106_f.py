"""Original HumanEval tests for HumanEval/106 (OpenAI, MIT License), wrapped for pytest."""
from he106_f import *  # noqa: F401,F403  (some checks use helper functions)
from he106_f import f as candidate

def check(candidate):

    assert candidate(5) == [1, 2, 6, 24, 15]
    assert candidate(7) == [1, 2, 6, 24, 15, 720, 28]
    assert candidate(1) == [1]
    assert candidate(3) == [1, 2, 6]


def test_humaneval_check():
    check(candidate)
