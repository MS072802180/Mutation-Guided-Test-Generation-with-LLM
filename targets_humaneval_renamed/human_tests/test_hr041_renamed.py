"""Original HumanEval tests for HumanEval/41, applied to the renamed variant."""
from hr041_renamed import *  # noqa: F401,F403
from hr041_renamed import solve as candidate



METADATA = {}


def check(candidate):
    assert candidate(2) == 4
    assert candidate(3) == 9
    assert candidate(4) == 16
    assert candidate(8) == 64
    assert candidate(10) == 100



def test_humaneval_check():
    check(candidate)
