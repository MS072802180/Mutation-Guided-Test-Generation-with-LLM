"""Original HumanEval tests for HumanEval/31, applied to the renamed variant."""
from hr031_renamed import *  # noqa: F401,F403
from hr031_renamed import solve as candidate



METADATA = {}


def check(candidate):
    assert candidate(6) == False
    assert candidate(101) == True
    assert candidate(11) == True
    assert candidate(13441) == True
    assert candidate(61) == True
    assert candidate(4) == False
    assert candidate(1) == False
    assert candidate(5) == True
    assert candidate(11) == True
    assert candidate(17) == True
    assert candidate(5 * 17) == False
    assert candidate(11 * 7) == False
    assert candidate(13441 * 19) == False



def test_humaneval_check():
    check(candidate)
