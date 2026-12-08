"""Original HumanEval tests for HumanEval/138 (OpenAI, MIT License), wrapped for pytest."""
from he138_is_equal_to_sum_even import *  # noqa: F401,F403  (some checks use helper functions)
from he138_is_equal_to_sum_even import is_equal_to_sum_even as candidate

def check(candidate):
    assert candidate(4) == False
    assert candidate(6) == False
    assert candidate(8) == True
    assert candidate(10) == True
    assert candidate(11) == False
    assert candidate(12) == True
    assert candidate(13) == False
    assert candidate(16) == True


def test_humaneval_check():
    check(candidate)
