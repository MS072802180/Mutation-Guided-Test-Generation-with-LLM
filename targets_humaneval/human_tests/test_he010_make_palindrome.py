"""Original HumanEval tests for HumanEval/10 (OpenAI, MIT License), wrapped for pytest."""
from he010_make_palindrome import *  # noqa: F401,F403  (some checks use helper functions)
from he010_make_palindrome import make_palindrome as candidate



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
