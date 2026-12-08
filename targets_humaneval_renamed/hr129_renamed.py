"""HumanEval/129 (renamed variant of minPath)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1, arg2):
    """
    Given a arg1 with N rows and N columns (N >= 2) and a positive integer arg2, 
    each cell of the arg1 contains a value. Every integer in the range [1, N * N]
    inclusive appears exactly once on the cells of the arg1.

    You have to find the minimum path of length arg2 in the arg1. You can start
    from any cell, and in each step you can move to any of the neighbor cells,
    in other words, you can go to cells which share an edge with you current
    cell.
    Please note that a path of length arg2 means visiting exactly arg2 cells (not
    necessarily distinct).
    You CANNOT go off the arg1.
    A path A (of length arg2) is considered less than a path B (of length arg2) if
    after making the ordered lists of the values on the cells that A and B go
    through (let's call them lst_A and lst_B), lst_A is lexicographically less
    than lst_B, in other words, there exist an integer index i (1 <= i <= arg2)
    such that lst_A[i] < lst_B[i] and for any j (1 <= j < i) we have
    lst_A[j] = lst_B[j].
    It is guaranteed that the answer is unique.
    Return an ordered list of the values on the cells that the minimum path go through.

    Examples:

        Input: arg1 = [ [1,2,3], [4,5,6], [7,8,9]], arg2 = 3
        Output: [1, 2, 1]

        Input: arg1 = [ [5,9,3], [4,1,6], [7,8,2]], arg2 = 1
        Output: [1]
    """
    v1 = len(arg1)
    v2 = v1 * v1 + 1
    for v3 in range(v1):
        for v5 in range(v1):
            if arg1[v3][v5] == 1:
                v6 = []
                if v3 != 0:
                    v6.append(arg1[v3 - 1][v5])
                if v5 != 0:
                    v6.append(arg1[v3][v5 - 1])
                if v3 != v1 - 1:
                    v6.append(arg1[v3 + 1][v5])
                if v5 != v1 - 1:
                    v6.append(arg1[v3][v5 + 1])
                v2 = min(v6)
    v4 = []
    for v3 in range(arg2):
        if v3 % 2 == 0:
            v4.append(1)
        else:
            v4.append(v2)
    return v4
