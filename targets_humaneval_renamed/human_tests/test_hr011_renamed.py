"""Original HumanEval tests for HumanEval/11, applied to the renamed variant."""
from hr011_renamed import *  # noqa: F401,F403
from hr011_renamed import solve as candidate



METADATA = {
    'author': 'jt',
    'dataset': 'test'
}


def check(candidate):
    assert candidate('111000', '101010') == '010010'
    assert candidate('1', '1') == '0'
    assert candidate('0101', '0000') == '0101'


def test_humaneval_check():
    check(candidate)
