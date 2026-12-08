"""Original HumanEval tests for HumanEval/42 (OpenAI, MIT License), wrapped for pytest."""
from he042_incr_list import *  # noqa: F401,F403  (some checks use helper functions)
from he042_incr_list import incr_list as candidate



METADATA = {}


def check(candidate):
    assert candidate([]) == []
    assert candidate([3, 2, 1]) == [4, 3, 2]
    assert candidate([5, 2, 5, 2, 3, 3, 9, 0, 123]) == [6, 3, 6, 3, 4, 4, 10, 1, 124]



def test_humaneval_check():
    check(candidate)
