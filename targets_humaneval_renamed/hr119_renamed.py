"""HumanEval/119 (renamed variant of match_parens)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """
    You are given a list of two strings, both strings consist of open
    parentheses '(' or close parentheses ')' only.
    Your job is to v2 if it is possible to concatenate the two strings in
    some order, that the resulting string will be good.
    A string S is considered to be good if and only if all parentheses in S
    are balanced. For example: the string '(())()' is good, while the string
    '())' is not.
    Return 'Yes' if there's a way to make a good string, and return 'No' otherwise.

    Examples:
    solve(['()(', ')']) == 'Yes'
    solve([')', ')']) == 'No'
    """

    def v2(v1):
        v5 = 0
        for v6 in v1:
            if v6 == '(':
                v5 = v5 + 1
            else:
                v5 = v5 - 1
            if v5 < 0:
                return False
        return True if v5 == 0 else False
    v3 = arg1[0] + arg1[1]
    v4 = arg1[1] + arg1[0]
    return 'Yes' if v2(v3) or v2(v4) else 'No'
