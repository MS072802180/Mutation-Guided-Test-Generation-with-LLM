"""Original HumanEval tests for HumanEval/12 (OpenAI, MIT License), wrapped for pytest."""
from he012_longest import *  # noqa: F401,F403  (some checks use helper functions)
from he012_longest import longest as candidate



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
