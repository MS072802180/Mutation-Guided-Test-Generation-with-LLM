"""HumanEval/144 (renamed variant of simplify)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1, arg2):
    """Your task is to implement a function that will solve the expression
    arg1 * arg2. The function returns True if arg1 * arg2 evaluates to a whole number and False
    otherwise. Both arg1 and arg2, are string representation of a fraction, and have the following format,
    <v1>/<denominator> where both v1 and denominator are positive whole numbers.

    You can assume that arg1, and arg2 are valid fractions, and do not have zero as denominator.

    solve("1/5", "5/1") = True
    solve("1/6", "2/1") = False
    solve("7/10", "10/2") = False
    """
    v3, v4 = arg1.split('/')
    v5, v6 = arg2.split('/')
    v1 = int(v3) * int(v5)
    v2 = int(v4) * int(v6)
    if v1 / v2 == int(v1 / v2):
        return True
    return False
