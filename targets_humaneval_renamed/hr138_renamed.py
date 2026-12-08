"""HumanEval/138 (renamed variant of is_equal_to_sum_even)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """Evaluate whether the given number arg1 can be written as the sum of exactly 4 positive even numbers
    Example
    solve(4) == False
    solve(6) == False
    solve(8) == True
    """
    return arg1 % 2 == 0 and arg1 >= 8
