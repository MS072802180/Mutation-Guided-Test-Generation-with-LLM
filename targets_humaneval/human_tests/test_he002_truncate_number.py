"""Original HumanEval tests for HumanEval/2 (OpenAI, MIT License), wrapped for pytest."""
from he002_truncate_number import *  # noqa: F401,F403  (some checks use helper functions)
from he002_truncate_number import truncate_number as candidate



METADATA = {
    'author': 'jt',
    'dataset': 'test'
}


def check(candidate):
    assert candidate(3.5) == 0.5
    assert abs(candidate(1.33) - 0.33) < 1e-6
    assert abs(candidate(123.456) - 0.456) < 1e-6


def test_humaneval_check():
    check(candidate)
