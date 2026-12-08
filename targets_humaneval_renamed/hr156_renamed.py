"""HumanEval/156 (renamed variant of int_to_mini_roman)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """
    Given a positive integer, obtain its roman numeral equivalent as a string,
    and return it in lowercase.
    Restrictions: 1 <= v1 <= 1000

    Examples:
    >>> solve(19) == 'xix'
    >>> solve(152) == 'clii'
    >>> solve(426) == 'cdxxvi'
    """
    v1 = [1, 4, 5, 9, 10, 40, 50, 90, 100, 400, 500, 900, 1000]
    v2 = ['I', 'IV', 'V', 'IX', 'X', 'XL', 'L', 'XC', 'C', 'CD', 'D', 'CM', 'M']
    v3 = 12
    v4 = ''
    while arg1:
        v5 = arg1 // v1[v3]
        arg1 %= v1[v3]
        while v5:
            v4 += v2[v3]
            v5 -= 1
        v3 -= 1
    return v4.lower()
