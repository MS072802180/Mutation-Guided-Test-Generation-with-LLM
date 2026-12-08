"""Original HumanEval tests for HumanEval/18 (OpenAI, MIT License), wrapped for pytest."""
from he018_how_many_times import *  # noqa: F401,F403  (some checks use helper functions)
from he018_how_many_times import how_many_times as candidate



METADATA = {
    'author': 'jt',
    'dataset': 'test'
}


def check(candidate):
    assert candidate('', 'x') == 0
    assert candidate('xyxyxyx', 'x') == 4
    assert candidate('cacacacac', 'cac') == 4
    assert candidate('john doe', 'john') == 1


def test_humaneval_check():
    check(candidate)
