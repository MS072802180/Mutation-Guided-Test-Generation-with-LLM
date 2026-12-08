"""Original HumanEval tests for HumanEval/59 (OpenAI, MIT License), wrapped for pytest."""
from he059_largest_prime_factor import *  # noqa: F401,F403  (some checks use helper functions)
from he059_largest_prime_factor import largest_prime_factor as candidate



METADATA = {}


def check(candidate):
    assert candidate(15) == 5
    assert candidate(27) == 3
    assert candidate(63) == 7
    assert candidate(330) == 11
    assert candidate(13195) == 29



def test_humaneval_check():
    check(candidate)
