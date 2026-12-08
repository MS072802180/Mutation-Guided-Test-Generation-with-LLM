"""Original HumanEval tests for HumanEval/28, applied to the renamed variant."""
from hr028_renamed import *  # noqa: F401,F403
from hr028_renamed import solve as candidate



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
