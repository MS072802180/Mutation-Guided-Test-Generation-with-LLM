"""Original HumanEval tests for HumanEval/48, applied to the renamed variant."""
from hr048_renamed import *  # noqa: F401,F403
from hr048_renamed import solve as candidate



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
