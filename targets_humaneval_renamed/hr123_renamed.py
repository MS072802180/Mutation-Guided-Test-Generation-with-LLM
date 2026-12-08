"""HumanEval/123 (renamed variant of get_odd_collatz)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """
    Given a positive integer arg1, return a sorted list that has the odd numbers in collatz sequence.

    The Collatz conjecture is a conjecture in mathematics that concerns a sequence defined
    as follows: start with any positive integer arg1. Then each term is obtained from the 
    previous term as follows: if the previous term is even, the next term is one half of 
    the previous term. If the previous term is odd, the next term is 3 times the previous
    term plus 1. The conjecture is that no matter what value of arg1, the sequence will always reach 1.

    Note: 
        1. Collatz(1) is [1].
        2. returned list sorted in increasing order.

    For example:
    solve(5) returns [1, 5] # The collatz sequence for 5 is [5, 16, 8, 4, 2, 1], so the odd numbers are only 1, and 5.
    """
    if arg1 % 2 == 0:
        v1 = []
    else:
        v1 = [arg1]
    while arg1 > 1:
        if arg1 % 2 == 0:
            arg1 = arg1 / 2
        else:
            arg1 = arg1 * 3 + 1
        if arg1 % 2 == 1:
            v1.append(int(arg1))
    return sorted(v1)
