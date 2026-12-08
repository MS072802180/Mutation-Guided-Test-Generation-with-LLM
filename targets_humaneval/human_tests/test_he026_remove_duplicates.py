"""Original HumanEval tests for HumanEval/26 (OpenAI, MIT License), wrapped for pytest."""
from he026_remove_duplicates import *  # noqa: F401,F403  (some checks use helper functions)
from he026_remove_duplicates import remove_duplicates as candidate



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
