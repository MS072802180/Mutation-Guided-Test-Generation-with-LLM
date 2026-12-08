"""Original HumanEval tests for HumanEval/55, applied to the renamed variant."""
from hr055_renamed import *  # noqa: F401,F403
from hr055_renamed import solve as candidate



METADATA = {}


def check(candidate):
    assert candidate(10) == 55
    assert candidate(1) == 1
    assert candidate(8) == 21
    assert candidate(11) == 89
    assert candidate(12) == 144



def test_humaneval_check():
    check(candidate)
