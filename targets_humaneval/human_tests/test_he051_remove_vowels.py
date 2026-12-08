"""Original HumanEval tests for HumanEval/51 (OpenAI, MIT License), wrapped for pytest."""
from he051_remove_vowels import *  # noqa: F401,F403  (some checks use helper functions)
from he051_remove_vowels import remove_vowels as candidate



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
