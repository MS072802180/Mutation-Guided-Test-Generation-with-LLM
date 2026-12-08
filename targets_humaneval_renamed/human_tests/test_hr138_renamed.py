"""Original HumanEval tests for HumanEval/138, applied to the renamed variant."""
from hr138_renamed import *  # noqa: F401,F403
from hr138_renamed import solve as candidate

def check(candidate):
    assert candidate(4) == False
    assert candidate(6) == False
    assert candidate(8) == True
    assert candidate(10) == True
    assert candidate(11) == False
    assert candidate(12) == True
    assert candidate(13) == False
    assert candidate(16) == True


def test_humaneval_check():
    check(candidate)
