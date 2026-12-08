"""HumanEval/85 (renamed variant of add)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """Given a non-empty list of integers arg1. solve the even elements that are at odd indices..


    Examples:
        solve([4, 2, 6, 7]) ==> 2 
    """
    return sum([arg1[v1] for v1 in range(1, len(arg1), 2) if arg1[v1] % 2 == 0])
