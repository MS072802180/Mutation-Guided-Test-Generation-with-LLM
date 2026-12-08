"""HumanEval/83 (renamed variant of starts_one_ends)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """
    Given a positive integer arg1, return the count of the numbers of arg1-digit
    positive integers that start or end with 1.
    """
    if arg1 == 1:
        return 1
    return 18 * 10 ** (arg1 - 2)
