"""Original HumanEval tests for HumanEval/49, applied to the renamed variant."""
from hr049_renamed import *  # noqa: F401,F403
from hr049_renamed import solve as candidate



METADATA = {}


def check(candidate):
    assert candidate(3, 5) == 3
    assert candidate(1101, 101) == 2
    assert candidate(0, 101) == 1
    assert candidate(3, 11) == 8
    assert candidate(100, 101) == 1
    assert candidate(30, 5) == 4
    assert candidate(31, 5) == 3



def test_humaneval_check():
    check(candidate)
