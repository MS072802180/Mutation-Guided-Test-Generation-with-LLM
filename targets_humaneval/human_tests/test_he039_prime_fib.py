"""Original HumanEval tests for HumanEval/39 (OpenAI, MIT License), wrapped for pytest."""
from he039_prime_fib import *  # noqa: F401,F403  (some checks use helper functions)
from he039_prime_fib import prime_fib as candidate



METADATA = {}


def check(candidate):
    assert candidate(1) == 2
    assert candidate(2) == 3
    assert candidate(3) == 5
    assert candidate(4) == 13
    assert candidate(5) == 89
    assert candidate(6) == 233
    assert candidate(7) == 1597
    assert candidate(8) == 28657
    assert candidate(9) == 514229
    assert candidate(10) == 433494437



def test_humaneval_check():
    check(candidate)
