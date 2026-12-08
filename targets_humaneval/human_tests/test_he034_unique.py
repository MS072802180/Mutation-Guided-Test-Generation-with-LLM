"""Original HumanEval tests for HumanEval/34 (OpenAI, MIT License), wrapped for pytest."""
from he034_unique import *  # noqa: F401,F403  (some checks use helper functions)
from he034_unique import unique as candidate



METADATA = {}


def check(candidate):
    assert candidate([5, 3, 5, 2, 3, 3, 9, 0, 123]) == [0, 2, 3, 5, 9, 123]



def test_humaneval_check():
    check(candidate)
