"""Original HumanEval tests for HumanEval/38 (OpenAI, MIT License), wrapped for pytest."""
from he038_decode_cyclic import *  # noqa: F401,F403  (some checks use helper functions)
from he038_decode_cyclic import decode_cyclic as candidate



METADATA = {}


def check(candidate):
    from random import randint, choice
    import string

    letters = string.ascii_lowercase
    for _ in range(100):
        str = ''.join(choice(letters) for i in range(randint(10, 20)))
        encoded_str = encode_cyclic(str)
        assert candidate(encoded_str) == str



def test_humaneval_check():
    check(candidate)
