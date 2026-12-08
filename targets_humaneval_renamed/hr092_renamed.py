"""HumanEval/92 (renamed variant of any_int)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1, arg2, arg3):
    """
    Create a function that takes 3 numbers.
    Returns true if one of the numbers is equal to the sum of the other two, and all numbers are integers.
    Returns false in any other cases.
    
    Examples
    solve(5, 2, 7) ➞ True
    
    solve(3, 2, 2) ➞ False

    solve(3, -2, 1) ➞ True
    
    solve(3.6, -2.2, 2) ➞ False
  

    
    """
    if isinstance(arg1, int) and isinstance(arg2, int) and isinstance(arg3, int):
        if arg1 + arg2 == arg3 or arg1 + arg3 == arg2 or arg2 + arg3 == arg1:
            return True
        return False
    return False
