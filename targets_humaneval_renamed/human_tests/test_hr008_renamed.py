"""Original HumanEval tests for HumanEval/8, applied to the renamed variant."""
from hr008_renamed import *  # noqa: F401,F403
from hr008_renamed import solve as candidate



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
