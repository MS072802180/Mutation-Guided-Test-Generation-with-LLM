"""Original HumanEval tests for HumanEval/54 (OpenAI, MIT License), wrapped for pytest."""
from he054_same_chars import *  # noqa: F401,F403  (some checks use helper functions)
from he054_same_chars import same_chars as candidate



METADATA = {}


def check(candidate):
    assert candidate('eabcdzzzz', 'dddzzzzzzzddeddabc') == True
    assert candidate('abcd', 'dddddddabc') == True
    assert candidate('dddddddabc', 'abcd') == True
    assert candidate('eabcd', 'dddddddabc') == False
    assert candidate('abcd', 'dddddddabcf') == False
    assert candidate('eabcdzzzz', 'dddzzzzzzzddddabc') == False
    assert candidate('aabb', 'aaccc') == False



def test_humaneval_check():
    check(candidate)
