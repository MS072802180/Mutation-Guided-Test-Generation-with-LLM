"""Original HumanEval tests for HumanEval/125 (OpenAI, MIT License), wrapped for pytest."""
from he125_split_words import *  # noqa: F401,F403  (some checks use helper functions)
from he125_split_words import split_words as candidate

def check(candidate):

    assert candidate("Hello world!") == ["Hello","world!"]
    assert candidate("Hello,world!") == ["Hello","world!"]
    assert candidate("Hello world,!") == ["Hello","world,!"]
    assert candidate("Hello,Hello,world !") == ["Hello,Hello,world","!"]
    assert candidate("abcdef") == 3
    assert candidate("aaabb") == 2
    assert candidate("aaaBb") == 1
    assert candidate("") == 0


def test_humaneval_check():
    check(candidate)
