"""Original HumanEval tests for HumanEval/10, applied to the renamed variant."""
from hr010_renamed import *  # noqa: F401,F403
from hr010_renamed import solve as candidate



METADATA = {
    'author': 'jt',
    'dataset': 'test'
}


def check(candidate):
    assert candidate('') == ''
    assert candidate('x') == 'x'
    assert candidate('xyz') == 'xyzyx'
    assert candidate('xyx') == 'xyx'
    assert candidate('jerry') == 'jerryrrej'


def test_humaneval_check():
    check(candidate)
