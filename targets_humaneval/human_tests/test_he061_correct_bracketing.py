"""Original HumanEval tests for HumanEval/61 (OpenAI, MIT License), wrapped for pytest."""
from he061_correct_bracketing import *  # noqa: F401,F403  (some checks use helper functions)
from he061_correct_bracketing import correct_bracketing as candidate



METADATA = {}


def check(candidate):
    assert candidate("()")
    assert candidate("(()())")
    assert candidate("()()(()())()")
    assert candidate("()()((()()())())(()()(()))")
    assert not candidate("((()())))")
    assert not candidate(")(()")
    assert not candidate("(")
    assert not candidate("((((")
    assert not candidate(")")
    assert not candidate("(()")
    assert not candidate("()()(()())())(()")
    assert not candidate("()()(()())()))()")



def test_humaneval_check():
    check(candidate)
