"""HumanEval/147 (renamed variant of get_max_triples)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """
    You are given a positive integer arg1. You have to create an integer array a of length arg1.
        For each i (1 ≤ i ≤ arg1), the value of a[i] = i * i - i + 1.
        Return the number of triples (a[i], a[j], a[k]) of a where i < j < k, 
    and a[i] + a[j] + a[k] is a multiple of 3.

    Example :
        Input: arg1 = 5
        Output: 1
        Explanation: 
        a = [1, 3, 7, 13, 21]
        The only valid triple is (1, 7, 13).
    """
    v1 = [v3 * v3 - v3 + 1 for v3 in range(1, arg1 + 1)]
    v2 = []
    for v3 in range(arg1):
        for v4 in range(v3 + 1, arg1):
            for v5 in range(v4 + 1, arg1):
                if (v1[v3] + v1[v4] + v1[v5]) % 3 == 0:
                    v2 += [(v1[v3], v1[v4], v1[v5])]
    return len(v2)
