"""Original HumanEval tests for HumanEval/15 (OpenAI, MIT License), wrapped for pytest."""
from he015_string_sequence import *  # noqa: F401,F403  (some checks use helper functions)
from he015_string_sequence import string_sequence as candidate



METADATA = {
    'author': 'jt',
    'dataset': 'test'
}


def check(candidate):
    assert candidate(0) == '0'
    assert candidate(3) == '0 1 2 3'
    assert candidate(10) == '0 1 2 3 4 5 6 7 8 9 10'


def test_humaneval_check():
    check(candidate)
