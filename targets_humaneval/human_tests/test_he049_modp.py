"""Original HumanEval tests for HumanEval/49 (OpenAI, MIT License), wrapped for pytest."""
from he049_modp import *  # noqa: F401,F403  (some checks use helper functions)
from he049_modp import modp as candidate



METADATA = {}


def check(candidate):
    assert candidate(3, 5) == 3
    assert candidate(1101, 101) == 2
    assert candidate(0, 101) == 1
    assert candidate(3, 11) == 8
    assert candidate(100, 101) == 1
    assert candidate(30, 5) == 4
    assert candidate(31, 5) == 3



def test_humaneval_check():
    check(candidate)
