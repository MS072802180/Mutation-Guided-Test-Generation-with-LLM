"""HumanEval/75 (renamed variant of is_multiply_prime)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """Write arg1 function that returns true if the given number is the multiplication of 3 prime numbers
    and false otherwise.
    Knowing that (arg1) is less then 100. 
    Example:
    solve(30) == True
    30 = 2 * 3 * 5
    """

    def v2(v1):
        for v4 in range(2, v1):
            if v1 % v4 == 0:
                return False
        return True
    for v3 in range(2, 101):
        if not v2(v3):
            continue
        for v4 in range(2, 101):
            if not v2(v4):
                continue
            for v5 in range(2, 101):
                if not v2(v5):
                    continue
                if v3 * v4 * v5 == arg1:
                    return True
    return False
