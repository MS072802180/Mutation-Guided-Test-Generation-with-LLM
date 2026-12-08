"""HumanEval/16 (renamed variant of count_distinct_characters)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1: str) -> int:
    """ Given a arg1, find out how many distinct characters (regardless of case) does it consist of
    >>> solve('xyzXYZ')
    3
    >>> solve('Jerry')
    4
    """
    return len(set(arg1.lower()))
