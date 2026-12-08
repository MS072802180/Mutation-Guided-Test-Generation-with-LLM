"""Original HumanEval tests for HumanEval/31 (OpenAI, MIT License), wrapped for pytest."""
from he031_is_prime import *  # noqa: F401,F403  (some checks use helper functions)
from he031_is_prime import is_prime as candidate



METADATA = {}


def check(candidate):
    assert candidate(6) == False
    assert candidate(101) == True
    assert candidate(11) == True
    assert candidate(13441) == True
    assert candidate(61) == True
    assert candidate(4) == False
    assert candidate(1) == False
    assert candidate(5) == True
    assert candidate(11) == True
    assert candidate(17) == True
    assert candidate(5 * 17) == False
    assert candidate(11 * 7) == False
    assert candidate(13441 * 19) == False



def test_humaneval_check():
    check(candidate)
