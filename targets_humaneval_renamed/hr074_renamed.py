"""HumanEval/74 (renamed variant of total_match)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1, arg2):
    """
    Write a function that accepts two lists of strings and returns the list that has 
    total number of chars in the all strings of the list less than the other list.

    if the two lists have the same number of chars, return the first list.

    Examples
    solve([], []) ➞ []
    solve(['hi', 'admin'], ['hI', 'Hi']) ➞ ['hI', 'Hi']
    solve(['hi', 'admin'], ['hi', 'hi', 'admin', 'project']) ➞ ['hi', 'admin']
    solve(['hi', 'admin'], ['hI', 'hi', 'hi']) ➞ ['hI', 'hi', 'hi']
    solve(['4'], ['1', '2', '3', '4', '5']) ➞ ['4']
    """
    v1 = 0
    for v2 in arg1:
        v1 += len(v2)
    v3 = 0
    for v2 in arg2:
        v3 += len(v2)
    if v1 <= v3:
        return arg1
    else:
        return arg2
