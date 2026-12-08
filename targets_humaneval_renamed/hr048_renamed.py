"""HumanEval/48 (renamed variant of is_palindrome)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1: str):
    """
    Checks if given string is a palindrome
    >>> solve('')
    True
    >>> solve('aba')
    True
    >>> solve('aaaaa')
    True
    >>> solve('zbcd')
    False
    """
    for v1 in range(len(arg1)):
        if arg1[v1] != arg1[len(arg1) - 1 - v1]:
            return False
    return True
