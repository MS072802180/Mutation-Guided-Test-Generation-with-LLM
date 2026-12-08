"""HumanEval/110 (renamed variant of exchange)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1, arg2):
    """In this problem, you will implement a function that takes two lists of numbers,
    and determines whether it is possible to perform an solve of elements
    between them to make arg1 a list of only v2 numbers.
    There is no limit on the number of exchanged elements between arg1 and arg2.
    If it is possible to solve elements between the arg1 and arg2 to make
    all the elements of arg1 to be v2, return "YES".
    Otherwise, return "NO".
    For example:
    solve([1, 2, 3, 4], [1, 2, 3, 4]) => "YES"
    solve([1, 2, 3, 4], [1, 5, 3, 4]) => "NO"
    It is assumed that the input lists will be non-empty.
    """
    v1 = 0
    v2 = 0
    for v3 in arg1:
        if v3 % 2 == 1:
            v1 += 1
    for v3 in arg2:
        if v3 % 2 == 0:
            v2 += 1
    if v2 >= v1:
        return 'YES'
    return 'NO'
