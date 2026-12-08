"""HumanEval/15 (renamed variant of string_sequence)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1: int) -> str:
    """ Return a string containing space-delimited numbers starting from 0 upto arg1 inclusive.
    >>> solve(0)
    '0'
    >>> solve(5)
    '0 1 2 3 4 5'
    """
    return ' '.join([str(v1) for v1 in range(arg1 + 1)])
