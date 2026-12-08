"""Original HumanEval tests for HumanEval/22 (OpenAI, MIT License), wrapped for pytest."""
from he022_filter_integers import *  # noqa: F401,F403  (some checks use helper functions)
from he022_filter_integers import filter_integers as candidate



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
