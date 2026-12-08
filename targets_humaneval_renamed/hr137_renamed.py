"""HumanEval/137 (renamed variant of compare_one)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1, arg2):
    """
    Create arg1 function that takes integers, floats, or strings representing
    real numbers, and returns the larger variable in its given variable type.
    Return None if the values are equal.
    Note: If arg1 real number is represented as arg1 string, the floating point might be . or ,

    solve(1, 2.5) ➞ 2.5
    solve(1, "2,3") ➞ "2,3"
    solve("5,1", "6") ➞ "6"
    solve("1", 1) ➞ None
    """
    v1, v2 = (arg1, arg2)
    if isinstance(v1, str):
        v1 = v1.replace(',', '.')
    if isinstance(v2, str):
        v2 = v2.replace(',', '.')
    if float(v1) == float(v2):
        return None
    return arg1 if float(v1) > float(v2) else arg2
