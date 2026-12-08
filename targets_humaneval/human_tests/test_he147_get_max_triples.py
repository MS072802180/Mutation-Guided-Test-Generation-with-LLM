"""Original HumanEval tests for HumanEval/147 (OpenAI, MIT License), wrapped for pytest."""
from he147_get_max_triples import *  # noqa: F401,F403  (some checks use helper functions)
from he147_get_max_triples import get_max_triples as candidate

def check(candidate):

    assert candidate(5) == 1
    assert candidate(6) == 4
    assert candidate(10) == 36
    assert candidate(100) == 53361


def test_humaneval_check():
    check(candidate)
