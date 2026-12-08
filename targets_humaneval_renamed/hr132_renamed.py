"""HumanEval/132 (renamed variant of is_nested)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """
    Create a function that takes a arg1 as input which contains only square brackets.
    The function should return True if and only if there is a valid subsequence of brackets 
    where at least one bracket in the subsequence is nested.

    solve('[[]]') ➞ True
    solve('[]]]]]]][[[[[]') ➞ False
    solve('[][]') ➞ False
    solve('[]') ➞ False
    solve('[[][]]') ➞ True
    solve('[[]][[') ➞ True
    """
    v1 = []
    v2 = []
    for v3 in range(len(arg1)):
        if arg1[v3] == '[':
            v1.append(v3)
        else:
            v2.append(v3)
    v2.reverse()
    v4 = 0
    v3 = 0
    v5 = len(v2)
    for v6 in v1:
        if v3 < v5 and v6 < v2[v3]:
            v4 += 1
            v3 += 1
    return v4 >= 2
