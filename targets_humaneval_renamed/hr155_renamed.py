"""HumanEval/155 (renamed variant of even_odd_count)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """Given an integer. return a tuple that has the number of even and odd digits respectively.

     Example:
        solve(-12) ==> (1, 1)
        solve(123) ==> (1, 2)
    """
    v1 = 0
    v2 = 0
    for v3 in str(abs(arg1)):
        if int(v3) % 2 == 0:
            v1 += 1
        else:
            v2 += 1
    return (v1, v2)
