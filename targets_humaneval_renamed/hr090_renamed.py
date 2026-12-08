"""HumanEval/90 (renamed variant of next_smallest)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """
    You are given a list of integers.
    Write a function solve() that returns the 2nd smallest element of the list.
    Return None if there is no such element.
    
    solve([1, 2, 3, 4, 5]) == 2
    solve([5, 1, 4, 3, 2]) == 2
    solve([]) == None
    solve([1, 1]) == None
    """
    arg1 = sorted(set(arg1))
    return None if len(arg1) < 2 else arg1[1]
