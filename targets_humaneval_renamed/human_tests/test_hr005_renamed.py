"""Original HumanEval tests for HumanEval/5, applied to the renamed variant."""
from hr005_renamed import *  # noqa: F401,F403
from hr005_renamed import solve as candidate



METADATA = {
    'author': 'jt',
    'dataset': 'test'
}


def check(candidate):
    assert candidate([], 7) == []
    assert candidate([5, 6, 3, 2], 8) == [5, 8, 6, 8, 3, 8, 2]
    assert candidate([2, 2, 2], 2) == [2, 2, 2, 2, 2]


def test_humaneval_check():
    check(candidate)
