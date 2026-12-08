"""Original HumanEval tests for HumanEval/14, applied to the renamed variant."""
from hr014_renamed import *  # noqa: F401,F403
from hr014_renamed import solve as candidate



METADATA = {
    'author': 'jt',
    'dataset': 'test'
}


def check(candidate):
    assert candidate('') == []
    assert candidate('asdfgh') == ['a', 'as', 'asd', 'asdf', 'asdfg', 'asdfgh']
    assert candidate('WWW') == ['W', 'WW', 'WWW']


def test_humaneval_check():
    check(candidate)
