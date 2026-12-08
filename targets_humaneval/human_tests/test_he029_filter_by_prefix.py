"""Original HumanEval tests for HumanEval/29 (OpenAI, MIT License), wrapped for pytest."""
from he029_filter_by_prefix import *  # noqa: F401,F403  (some checks use helper functions)
from he029_filter_by_prefix import filter_by_prefix as candidate



METADATA = {
    'author': 'jt',
    'dataset': 'test'
}


def check(candidate):
    assert candidate([], 'john') == []
    assert candidate(['xxx', 'asd', 'xxy', 'john doe', 'xxxAAA', 'xxx'], 'xxx') == ['xxx', 'xxxAAA', 'xxx']


def test_humaneval_check():
    check(candidate)
