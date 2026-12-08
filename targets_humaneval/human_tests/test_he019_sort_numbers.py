"""Original HumanEval tests for HumanEval/19 (OpenAI, MIT License), wrapped for pytest."""
from he019_sort_numbers import *  # noqa: F401,F403  (some checks use helper functions)
from he019_sort_numbers import sort_numbers as candidate



METADATA = {
    'author': 'jt',
    'dataset': 'test'
}


def check(candidate):
    assert candidate('') == ''
    assert candidate('three') == 'three'
    assert candidate('three five nine') == 'three five nine'
    assert candidate('five zero four seven nine eight') == 'zero four five seven eight nine'
    assert candidate('six five four three two one zero') == 'zero one two three four five six'


def test_humaneval_check():
    check(candidate)
