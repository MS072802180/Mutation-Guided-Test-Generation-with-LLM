"""Original HumanEval tests for HumanEval/16 (OpenAI, MIT License), wrapped for pytest."""
from he016_count_distinct_characters import *  # noqa: F401,F403  (some checks use helper functions)
from he016_count_distinct_characters import count_distinct_characters as candidate



METADATA = {
    'author': 'jt',
    'dataset': 'test'
}


def check(candidate):
    assert candidate('') == 0
    assert candidate('abcde') == 5
    assert candidate('abcde' + 'cade' + 'CADE') == 5
    assert candidate('aaaaAAAAaaaa') == 1
    assert candidate('Jerry jERRY JeRRRY') == 5


def test_humaneval_check():
    check(candidate)
