"""Original HumanEval tests for HumanEval/6, applied to the renamed variant."""
from hr006_renamed import *  # noqa: F401,F403
from hr006_renamed import solve as candidate



METADATA = {
    'author': 'jt',
    'dataset': 'test'
}


def check(candidate):
    assert candidate('(()()) ((())) () ((())()())') == [2, 3, 1, 3]
    assert candidate('() (()) ((())) (((())))') == [1, 2, 3, 4]
    assert candidate('(()(())((())))') == [4]


def test_humaneval_check():
    check(candidate)
