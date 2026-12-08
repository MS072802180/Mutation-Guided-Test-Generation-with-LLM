"""Original HumanEval tests for HumanEval/12, applied to the renamed variant."""
from hr012_renamed import *  # noqa: F401,F403
from hr012_renamed import solve as candidate



METADATA = {
    'author': 'jt',
    'dataset': 'test'
}


def check(candidate):
    assert candidate([]) == None
    assert candidate(['x', 'y', 'z']) == 'x'
    assert candidate(['x', 'yyy', 'zzzz', 'www', 'kkkk', 'abc']) == 'zzzz'


def test_humaneval_check():
    check(candidate)
