"""HumanEval/151 (renamed variant of double_the_difference)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """
    Given a list of numbers, return the sum of squares of the numbers
    in the list that are odd. Ignore numbers that are negative or not integers.
    
    solve([1, 3, 2, 0]) == 1 + 9 + 0 + 0 = 10
    solve([-1, -2, 0]) == 0
    solve([9, -2]) == 81
    solve([0]) == 0  
   
    If the input list is empty, return 0.
    """
    return sum([v1 ** 2 for v1 in arg1 if v1 > 0 and v1 % 2 != 0 and ('.' not in str(v1))])
