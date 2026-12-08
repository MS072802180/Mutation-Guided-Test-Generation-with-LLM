"""Original HumanEval tests for HumanEval/112 (OpenAI, MIT License), wrapped for pytest."""
from he112_reverse_delete import *  # noqa: F401,F403  (some checks use helper functions)
from he112_reverse_delete import reverse_delete as candidate

def check(candidate):

    assert candidate("abcde","ae") == ('bcd',False)
    assert candidate("abcdef", "b") == ('acdef',False)
    assert candidate("abcdedcba","ab") == ('cdedc',True)
    assert candidate("dwik","w") == ('dik',False)
    assert candidate("a","a") == ('',True)
    assert candidate("abcdedcba","") == ('abcdedcba',True)
    assert candidate("abcdedcba","v") == ('abcdedcba',True)
    assert candidate("vabba","v") == ('abba',True)
    assert candidate("mamma", "mia") == ("", True)


def test_humaneval_check():
    check(candidate)
