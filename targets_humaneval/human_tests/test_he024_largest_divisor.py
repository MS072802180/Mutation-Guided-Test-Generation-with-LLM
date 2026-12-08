"""Original HumanEval tests for HumanEval/24 (OpenAI, MIT License), wrapped for pytest."""
from he024_largest_divisor import *  # noqa: F401,F403  (some checks use helper functions)
from he024_largest_divisor import largest_divisor as candidate



METADATA = {
    'author': 'jt',
    'dataset': 'test'
}


def check(candidate):
    assert candidate(3) == 1
    assert candidate(7) == 1
    assert candidate(10) == 5
    assert candidate(100) == 50
    assert candidate(49) == 7


def test_humaneval_check():
    check(candidate)
