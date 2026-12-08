"""Original HumanEval tests for HumanEval/22, applied to the renamed variant."""
from hr022_renamed import *  # noqa: F401,F403
from hr022_renamed import solve as candidate



METADATA = {
    'author': 'jt',
    'dataset': 'test'
}


def check(candidate):
    assert candidate([]) == []
    assert candidate([4, {}, [], 23.2, 9, 'adasd']) == [4, 9]
    assert candidate([3, 'c', 3, 3, 'a', 'b']) == [3, 3, 3]


def test_humaneval_check():
    check(candidate)
