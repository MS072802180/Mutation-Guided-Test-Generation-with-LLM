"""HumanEval/18 (renamed variant of how_many_times)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1: str, arg2: str) -> int:
    """ Find how many v1 a given arg2 can be found in the original arg1. Count overlaping cases.
    >>> solve('', 'a')
    0
    >>> solve('aaa', 'a')
    3
    >>> solve('aaaa', 'aa')
    3
    """
    v1 = 0
    for v2 in range(len(arg1) - len(arg2) + 1):
        if arg1[v2:v2 + len(arg2)] == arg2:
            v1 += 1
    return v1
