"""Original HumanEval tests for HumanEval/6 (OpenAI, MIT License), wrapped for pytest."""
from he006_parse_nested_parens import *  # noqa: F401,F403  (some checks use helper functions)
from he006_parse_nested_parens import parse_nested_parens as candidate



METADATA = {
    'author': 'jt',
    'dataset': 'test'
}


def check(candidate):
    assert candidate('(()()) ((())) () ((())()())') == [2, 3, 1, 3]
    assert candidate('() (()) ((())) (((())))') == [1, 2, 3, 4]
    assert candidate('(()(())((())))') == [4]


def test_humaneval_check():
    check(candidate)
