"""Original HumanEval tests for HumanEval/9 (OpenAI, MIT License), wrapped for pytest."""
from he009_rolling_max import *  # noqa: F401,F403  (some checks use helper functions)
from he009_rolling_max import rolling_max as candidate



METADATA = {
    'author': 'jt',
    'dataset': 'test'
}


def check(candidate):
    assert candidate([]) == []
    assert candidate([1, 2, 3, 4]) == [1, 2, 3, 4]
    assert candidate([4, 3, 2, 1]) == [4, 4, 4, 4]
    assert candidate([3, 2, 3, 100, 3]) == [3, 3, 3, 100, 100]


def test_humaneval_check():
    check(candidate)
