"""HumanEval/31 (renamed variant of is_prime)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """Return true if a given number is prime, and false otherwise.
    >>> solve(6)
    False
    >>> solve(101)
    True
    >>> solve(11)
    True
    >>> solve(13441)
    True
    >>> solve(61)
    True
    >>> solve(4)
    False
    >>> solve(1)
    False
    """
    if arg1 < 2:
        return False
    for v1 in range(2, arg1 - 1):
        if arg1 % v1 == 0:
            return False
    return True
