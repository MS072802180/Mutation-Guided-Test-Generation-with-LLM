"""Original HumanEval tests for HumanEval/16, applied to the renamed variant."""
from hr016_renamed import *  # noqa: F401,F403
from hr016_renamed import solve as candidate



METADATA = {
    'author': 'jt',
    'dataset': 'test'
}


def check(candidate):
    assert candidate('') == 0
    assert candidate('abcde') == 5
    assert candidate('abcde' + 'cade' + 'CADE') == 5
    assert candidate('aaaaAAAAaaaa') == 1
    assert candidate('Jerry jERRY JeRRRY') == 5


def test_humaneval_check():
    check(candidate)
