"""Original HumanEval tests for HumanEval/147, applied to the renamed variant."""
from hr147_renamed import *  # noqa: F401,F403
from hr147_renamed import solve as candidate

def check(candidate):

    assert candidate(5) == 1
    assert candidate(6) == 4
    assert candidate(10) == 36
    assert candidate(100) == 53361


def test_humaneval_check():
    check(candidate)
