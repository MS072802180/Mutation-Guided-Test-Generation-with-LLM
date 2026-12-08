"""Original HumanEval tests for HumanEval/29, applied to the renamed variant."""
from hr029_renamed import *  # noqa: F401,F403
from hr029_renamed import solve as candidate



METADATA = {
    'author': 'jt',
    'dataset': 'test'
}


def check(candidate):
    assert candidate([], 'john') == []
    assert candidate(['xxx', 'asd', 'xxy', 'john doe', 'xxxAAA', 'xxx'], 'xxx') == ['xxx', 'xxxAAA', 'xxx']


def test_humaneval_check():
    check(candidate)
