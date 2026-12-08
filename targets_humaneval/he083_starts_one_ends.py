"""HumanEval/83: starts_one_ends

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Module = task prompt + canonical solution."""

def starts_one_ends(n):
    """
    Given a positive integer n, return the count of the numbers of n-digit
    positive integers that start or end with 1.
    """
    if n == 1: return 1
    return 18 * (10 ** (n - 2))
