"""Original HumanEval tests for HumanEval/1 (OpenAI, MIT License), wrapped for pytest."""
from he001_separate_paren_groups import *  # noqa: F401,F403  (some checks use helper functions)
from he001_separate_paren_groups import separate_paren_groups as candidate



METADATA = {
    'author': 'jt',
    'dataset': 'test'
}


def check(candidate):
    assert candidate('(()()) ((())) () ((())()())') == [
        '(()())', '((()))', '()', '((())()())'
    ]
    assert candidate('() (()) ((())) (((())))') == [
        '()', '(())', '((()))', '(((())))'
    ]
    assert candidate('(()(())((())))') == [
        '(()(())((())))'
    ]
    assert candidate('( ) (( )) (( )( ))') == ['()', '(())', '(()())']


def test_humaneval_check():
    check(candidate)
