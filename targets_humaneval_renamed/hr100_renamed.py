"""HumanEval/100 (renamed variant of make_a_pile)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """
    Given a positive integer arg1, you have to make a pile of arg1 levels of stones.
    The first level has arg1 stones.
    The number of stones in the next level is:
        - the next odd number if arg1 is odd.
        - the next even number if arg1 is even.
    Return the number of stones in each level in a list, where element at index
    i represents the number of stones in the level (i+1).

    Examples:
    >>> solve(3)
    [3, 5, 7]
    """
    return [arg1 + 2 * v1 for v1 in range(arg1)]
