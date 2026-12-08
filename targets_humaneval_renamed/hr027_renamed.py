"""HumanEval/27 (renamed variant of flip_case)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1: str) -> str:
    """ For a given arg1, flip lowercase characters to uppercase and uppercase to lowercase.
    >>> solve('Hello')
    'hELLO'
    """
    return arg1.swapcase()
