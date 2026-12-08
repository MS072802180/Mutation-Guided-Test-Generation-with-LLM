"""Original HumanEval tests for HumanEval/125, applied to the renamed variant."""
from hr125_renamed import *  # noqa: F401,F403
from hr125_renamed import solve as candidate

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
