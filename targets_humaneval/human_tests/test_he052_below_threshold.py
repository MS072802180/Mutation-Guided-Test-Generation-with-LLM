"""Original HumanEval tests for HumanEval/52 (OpenAI, MIT License), wrapped for pytest."""
from he052_below_threshold import *  # noqa: F401,F403  (some checks use helper functions)
from he052_below_threshold import below_threshold as candidate



METADATA = {}


def check(candidate):
    assert candidate([1, 2, 4, 10], 100)
    assert not candidate([1, 20, 4, 10], 5)
    assert candidate([1, 20, 4, 10], 21)
    assert candidate([1, 20, 4, 10], 22)
    assert candidate([1, 8, 4, 10], 11)
    assert not candidate([1, 8, 4, 10], 10)



def test_humaneval_check():
    check(candidate)
