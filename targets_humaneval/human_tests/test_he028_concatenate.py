"""Original HumanEval tests for HumanEval/28 (OpenAI, MIT License), wrapped for pytest."""
from he028_concatenate import *  # noqa: F401,F403  (some checks use helper functions)
from he028_concatenate import concatenate as candidate



METADATA = {
    'author': 'jt',
    'dataset': 'test'
}


def check(candidate):
    assert candidate([]) == ''
    assert candidate(['x', 'y', 'z']) == 'xyz'
    assert candidate(['x', 'y', 'z', 'w', 'k']) == 'xyzwk'


def test_humaneval_check():
    check(candidate)
