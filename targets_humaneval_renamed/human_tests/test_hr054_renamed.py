"""Original HumanEval tests for HumanEval/54, applied to the renamed variant."""
from hr054_renamed import *  # noqa: F401,F403
from hr054_renamed import solve as candidate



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
