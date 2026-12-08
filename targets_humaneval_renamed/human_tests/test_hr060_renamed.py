"""Original HumanEval tests for HumanEval/60, applied to the renamed variant."""
from hr060_renamed import *  # noqa: F401,F403
from hr060_renamed import solve as candidate



METADATA = {}


def check(candidate):
    assert candidate(1) == 1
    assert candidate(6) == 21
    assert candidate(11) == 66
    assert candidate(30) == 465
    assert candidate(100) == 5050



def test_humaneval_check():
    check(candidate)
