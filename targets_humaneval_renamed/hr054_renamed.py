"""HumanEval/54 (renamed variant of same_chars)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1: str, arg2: str):
    """
    Check if two words have the same characters.
    >>> solve('eabcdzzzz', 'dddzzzzzzzddeddabc')
    True
    >>> solve('abcd', 'dddddddabc')
    True
    >>> solve('dddddddabc', 'abcd')
    True
    >>> solve('eabcd', 'dddddddabc')
    False
    >>> solve('abcd', 'dddddddabce')
    False
    >>> solve('eabcdzzzz', 'dddzzzzzzzddddabc')
    False
    """
    return set(arg1) == set(arg2)
