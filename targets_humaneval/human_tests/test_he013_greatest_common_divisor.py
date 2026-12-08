"""Original HumanEval tests for HumanEval/13 (OpenAI, MIT License), wrapped for pytest."""
from he013_greatest_common_divisor import *  # noqa: F401,F403  (some checks use helper functions)
from he013_greatest_common_divisor import greatest_common_divisor as candidate



METADATA = {
    'author': 'jt',
    'dataset': 'test'
}


def check(candidate):
    assert candidate(3, 7) == 1
    assert candidate(10, 15) == 5
    assert candidate(49, 14) == 7
    assert candidate(144, 60) == 12


def test_humaneval_check():
    check(candidate)
