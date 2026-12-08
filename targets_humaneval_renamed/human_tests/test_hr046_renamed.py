"""Original HumanEval tests for HumanEval/46, applied to the renamed variant."""
from hr046_renamed import *  # noqa: F401,F403
from hr046_renamed import solve as candidate



METADATA = {}


def check(candidate):
    assert candidate(5) == 4
    assert candidate(8) == 28
    assert candidate(10) == 104
    assert candidate(12) == 386



def test_humaneval_check():
    check(candidate)
