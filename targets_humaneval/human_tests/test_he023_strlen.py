"""Original HumanEval tests for HumanEval/23 (OpenAI, MIT License), wrapped for pytest."""
from he023_strlen import *  # noqa: F401,F403  (some checks use helper functions)
from he023_strlen import strlen as candidate



METADATA = {
    'author': 'jt',
    'dataset': 'test'
}


def check(candidate):
    assert candidate('') == 0
    assert candidate('x') == 1
    assert candidate('asdasnakj') == 9


def test_humaneval_check():
    check(candidate)
