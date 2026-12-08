"""Original HumanEval tests for HumanEval/17 (OpenAI, MIT License), wrapped for pytest."""
from he017_parse_music import *  # noqa: F401,F403  (some checks use helper functions)
from he017_parse_music import parse_music as candidate



METADATA = {
    'author': 'jt',
    'dataset': 'test'
}


def check(candidate):
    assert candidate('') == []
    assert candidate('o o o o') == [4, 4, 4, 4]
    assert candidate('.| .| .| .|') == [1, 1, 1, 1]
    assert candidate('o| o| .| .| o o o o') == [2, 2, 1, 1, 4, 4, 4, 4]
    assert candidate('o| .| o| .| o o| o o|') == [2, 1, 2, 1, 4, 2, 4, 2]


def test_humaneval_check():
    check(candidate)
