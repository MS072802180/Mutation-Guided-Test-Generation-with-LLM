"""Original HumanEval tests for HumanEval/23, applied to the renamed variant."""
from hr023_renamed import *  # noqa: F401,F403
from hr023_renamed import solve as candidate



METADATA = {
    'author': 'jt',
    'dataset': 'test'
}


def check(candidate):
    assert candidate('') == 0
    assert candidate('x') == 1
    assert candidate('asdasnakj') == 9


def test_humaneval_check():
    check(candidate)
