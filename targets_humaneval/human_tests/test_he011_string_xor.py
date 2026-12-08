"""Original HumanEval tests for HumanEval/11 (OpenAI, MIT License), wrapped for pytest."""
from he011_string_xor import *  # noqa: F401,F403  (some checks use helper functions)
from he011_string_xor import string_xor as candidate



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
