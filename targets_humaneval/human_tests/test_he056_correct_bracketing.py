"""Original HumanEval tests for HumanEval/56 (OpenAI, MIT License), wrapped for pytest."""
from he056_correct_bracketing import *  # noqa: F401,F403  (some checks use helper functions)
from he056_correct_bracketing import correct_bracketing as candidate



METADATA = {}


def check(candidate):
    assert candidate("<>")
    assert candidate("<<><>>")
    assert candidate("<><><<><>><>")
    assert candidate("<><><<<><><>><>><<><><<>>>")
    assert not candidate("<<<><>>>>")
    assert not candidate("><<>")
    assert not candidate("<")
    assert not candidate("<<<<")
    assert not candidate(">")
    assert not candidate("<<>")
    assert not candidate("<><><<><>><>><<>")
    assert not candidate("<><><<><>><>>><>")



def test_humaneval_check():
    check(candidate)
