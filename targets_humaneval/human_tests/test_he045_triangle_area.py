"""Original HumanEval tests for HumanEval/45 (OpenAI, MIT License), wrapped for pytest."""
from he045_triangle_area import *  # noqa: F401,F403  (some checks use helper functions)
from he045_triangle_area import triangle_area as candidate



METADATA = {}


def check(candidate):
    assert candidate(5, 3) == 7.5
    assert candidate(2, 2) == 2.0
    assert candidate(10, 8) == 40.0



def test_humaneval_check():
    check(candidate)
