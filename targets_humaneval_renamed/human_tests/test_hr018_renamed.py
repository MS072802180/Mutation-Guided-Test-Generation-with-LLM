"""Original HumanEval tests for HumanEval/18, applied to the renamed variant."""
from hr018_renamed import *  # noqa: F401,F403
from hr018_renamed import solve as candidate



METADATA = {
    'author': 'jt',
    'dataset': 'test'
}


def check(candidate):
    assert candidate('', 'x') == 0
    assert candidate('xyxyxyx', 'x') == 4
    assert candidate('cacacacac', 'cac') == 4
    assert candidate('john doe', 'john') == 1


def test_humaneval_check():
    check(candidate)
