"""Original HumanEval tests for HumanEval/75, applied to the renamed variant."""
from hr075_renamed import *  # noqa: F401,F403
from hr075_renamed import solve as candidate

def check(candidate):

    assert candidate(5) == False
    assert candidate(30) == True
    assert candidate(8) == True
    assert candidate(10) == False
    assert candidate(125) == True
    assert candidate(3 * 5 * 7) == True
    assert candidate(3 * 6 * 7) == False
    assert candidate(9 * 9 * 9) == False
    assert candidate(11 * 9 * 9) == False
    assert candidate(11 * 13 * 7) == True



def test_humaneval_check():
    check(candidate)
