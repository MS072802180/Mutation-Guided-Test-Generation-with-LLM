"""Original HumanEval tests for HumanEval/14 (OpenAI, MIT License), wrapped for pytest."""
from he014_all_prefixes import *  # noqa: F401,F403  (some checks use helper functions)
from he014_all_prefixes import all_prefixes as candidate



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
