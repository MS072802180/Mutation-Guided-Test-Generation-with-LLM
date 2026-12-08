"""Original HumanEval tests for HumanEval/48 (OpenAI, MIT License), wrapped for pytest."""
from he048_is_palindrome import *  # noqa: F401,F403  (some checks use helper functions)
from he048_is_palindrome import is_palindrome as candidate



METADATA = {}


def check(candidate):
    assert candidate('') == True
    assert candidate('aba') == True
    assert candidate('aaaaa') == True
    assert candidate('zbcd') == False
    assert candidate('xywyx') == True
    assert candidate('xywyz') == False
    assert candidate('xywzx') == False



def test_humaneval_check():
    check(candidate)
