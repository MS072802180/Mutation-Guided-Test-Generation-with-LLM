"""Original HumanEval tests for HumanEval/13, applied to the renamed variant."""
from hr013_renamed import *  # noqa: F401,F403
from hr013_renamed import solve as candidate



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
