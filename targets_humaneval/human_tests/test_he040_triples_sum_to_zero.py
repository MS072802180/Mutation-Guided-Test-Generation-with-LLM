"""Original HumanEval tests for HumanEval/40 (OpenAI, MIT License), wrapped for pytest."""
from he040_triples_sum_to_zero import *  # noqa: F401,F403  (some checks use helper functions)
from he040_triples_sum_to_zero import triples_sum_to_zero as candidate



METADATA = {}


def check(candidate):
    assert candidate([1, 3, 5, 0]) == False
    assert candidate([1, 3, 5, -1]) == False
    assert candidate([1, 3, -2, 1]) == True
    assert candidate([1, 2, 3, 7]) == False
    assert candidate([1, 2, 5, 7]) == False
    assert candidate([2, 4, -5, 3, 9, 7]) == True
    assert candidate([1]) == False
    assert candidate([1, 3, 5, -100]) == False
    assert candidate([100, 3, 5, -100]) == False



def test_humaneval_check():
    check(candidate)
