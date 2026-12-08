"""HumanEval/72 (renamed variant of will_it_fly)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1, arg2):
    """
    Write a function that returns True if the object arg1 will fly, and False otherwise.
    The object arg1 will fly if it's balanced (it is a palindromic list) and the sum of its elements is less than or equal the maximum possible weight arg2.

    Example:
    solve([1, 2], 5) ➞ False 
    # 1+2 is less than the maximum possible weight, but it's unbalanced.

    solve([3, 2, 3], 1) ➞ False
    # it's balanced, but 3+2+3 is more than the maximum possible weight.

    solve([3, 2, 3], 9) ➞ True
    # 3+2+3 is less than the maximum possible weight, and it's balanced.

    solve([3], 5) ➞ True
    # 3 is less than the maximum possible weight, and it's balanced.
    """
    if sum(arg1) > arg2:
        return False
    v1, v2 = (0, len(arg1) - 1)
    while v1 < v2:
        if arg1[v1] != arg1[v2]:
            return False
        v1 += 1
        v2 -= 1
    return True
