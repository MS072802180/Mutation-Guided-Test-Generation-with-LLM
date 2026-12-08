"""Original HumanEval tests for HumanEval/5 (OpenAI, MIT License), wrapped for pytest."""
from he005_intersperse import *  # noqa: F401,F403  (some checks use helper functions)
from he005_intersperse import intersperse as candidate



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
