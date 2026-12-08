"""Original HumanEval tests for HumanEval/161 (OpenAI, MIT License), wrapped for pytest."""
from he161_solve import *  # noqa: F401,F403  (some checks use helper functions)
from he161_solve import solve as candidate

def check(candidate):

    # Check some simple cases
    assert candidate("AsDf") == "aSdF"
    assert candidate("1234") == "4321"
    assert candidate("ab") == "AB"
    assert candidate("#a@C") == "#A@c"
    assert candidate("#AsdfW^45") == "#aSDFw^45"
    assert candidate("#6@2") == "2@6#"

    # Check some edge cases that are easy to work out by hand.
    assert candidate("#$a^D") == "#$A^d"
    assert candidate("#ccc") == "#CCC"

    # Don't remove this line:


def test_humaneval_check():
    check(candidate)
