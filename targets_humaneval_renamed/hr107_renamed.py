"""HumanEval/107 (renamed variant of even_odd_palindrome)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """
    Given a positive integer arg1, return a tuple that has the number of even and odd
    integer palindromes that fall within the range(1, arg1), inclusive.

    Example 1:

        Input: 3
        Output: (1, 2)
        Explanation:
        Integer palindrome are 1, 2, 3. one of them is even, and two of them are odd.

    Example 2:

        Input: 12
        Output: (4, 6)
        Explanation:
        Integer palindrome are 1, 2, 3, 4, 5, 6, 7, 8, 9, 11. four of them are even, and 6 of them are odd.

    Note:
        1. 1 <= arg1 <= 10^3
        2. returned tuple has the number of even and odd integer palindromes respectively.
    """

    def v1(arg1):
        return str(arg1) == str(arg1)[::-1]
    v2 = 0
    v3 = 0
    for v4 in range(1, arg1 + 1):
        if v4 % 2 == 1 and v1(v4):
            v3 += 1
        elif v4 % 2 == 0 and v1(v4):
            v2 += 1
    return (v2, v3)
