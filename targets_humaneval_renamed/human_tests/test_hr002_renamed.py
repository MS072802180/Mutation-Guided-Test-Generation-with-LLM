"""Original HumanEval tests for HumanEval/2, applied to the renamed variant."""
from hr002_renamed import *  # noqa: F401,F403
from hr002_renamed import solve as candidate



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
