"""Original HumanEval tests for HumanEval/51, applied to the renamed variant."""
from hr051_renamed import *  # noqa: F401,F403
from hr051_renamed import solve as candidate



METADATA = {}


def check(candidate):
    assert candidate('') == ''
    assert candidate("abcdef\nghijklm") == 'bcdf\nghjklm'
    assert candidate('fedcba') == 'fdcb'
    assert candidate('eeeee') == ''
    assert candidate('acBAA') == 'cB'
    assert candidate('EcBOO') == 'cB'
    assert candidate('ybcd') == 'ybcd'



def test_humaneval_check():
    check(candidate)
