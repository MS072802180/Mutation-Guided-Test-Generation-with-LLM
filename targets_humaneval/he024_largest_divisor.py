"""HumanEval/24: largest_divisor

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Module = task prompt + canonical solution."""


def largest_divisor(n: int) -> int:
    """ For a given number n, find the largest number that divides n evenly, smaller than n
    >>> largest_divisor(15)
    5
    """
    for i in reversed(range(n)):
        if n % i == 0:
            return i
