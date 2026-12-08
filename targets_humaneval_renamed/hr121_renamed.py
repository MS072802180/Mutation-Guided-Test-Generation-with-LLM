"""HumanEval/121 (renamed variant of solution)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """Given a non-empty list of integers, return the sum of all of the odd elements that are in even positions.
    

    Examples
    solve([5, 8, 7, 1]) ==> 12
    solve([3, 3, 3, 3, 3]) ==> 9
    solve([30, 13, 24, 321]) ==>0
    """
    return sum([v2 for v1, v2 in enumerate(arg1) if v1 % 2 == 0 and v2 % 2 == 1])
