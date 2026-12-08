"""Original HumanEval tests for HumanEval/8 (OpenAI, MIT License), wrapped for pytest."""
from he008_sum_product import *  # noqa: F401,F403  (some checks use helper functions)
from he008_sum_product import sum_product as candidate



METADATA = {
    'author': 'jt',
    'dataset': 'test'
}


def check(candidate):
    assert candidate([]) == (0, 1)
    assert candidate([1, 1, 1]) == (3, 1)
    assert candidate([100, 0]) == (100, 0)
    assert candidate([3, 5, 7]) == (3 + 5 + 7, 3 * 5 * 7)
    assert candidate([10]) == (10, 10)


def test_humaneval_check():
    check(candidate)
