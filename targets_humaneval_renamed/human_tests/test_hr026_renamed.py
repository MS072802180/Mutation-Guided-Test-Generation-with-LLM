"""Original HumanEval tests for HumanEval/26, applied to the renamed variant."""
from hr026_renamed import *  # noqa: F401,F403
from hr026_renamed import solve as candidate



METADATA = {
    'author': 'jt',
    'dataset': 'test'
}


def check(candidate):
    assert candidate([]) == []
    assert candidate([1, 2, 3, 4]) == [1, 2, 3, 4]
    assert candidate([1, 2, 3, 2, 4, 3, 5]) == [1, 4, 5]


def test_humaneval_check():
    check(candidate)
