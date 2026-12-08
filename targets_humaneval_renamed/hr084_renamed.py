"""HumanEval/84 (renamed variant of solve)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """Given a positive integer arg1, return the total sum of its digits in binary.
    
    Example
        For arg1 = 1000, the sum of digits will be 1 the output should be "1".
        For arg1 = 150, the sum of digits will be 6 the output should be "110".
        For arg1 = 147, the sum of digits will be 12 the output should be "1100".
    
    Variables:
        @arg1 integer
             Constraints: 0 ≤ arg1 ≤ 10000.
    Output:
         a string of binary number
    """
    return bin(sum((int(v1) for v1 in str(arg1))))[2:]
