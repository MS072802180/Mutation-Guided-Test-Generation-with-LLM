"""HumanEval/160 (renamed variant of do_algebra)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1, arg2):
    """
    Given two lists arg1, and arg2. The first list has basic algebra operations, and 
    the second list is a list of integers. Use the two given lists to build the algebric 
    v1 and return the evaluation of this v1.

    The basic algebra operations:
    Addition ( + ) 
    Subtraction ( - ) 
    Multiplication ( * ) 
    Floor division ( // ) 
    Exponentiation ( ** ) 

    Example:
    arg1['+', '*', '-']
    array = [2, 3, 4, 5]
    result = 2 + 3 * 4 - 5
    => result = 9

    Note:
        The length of arg1 list is equal to the length of arg2 list minus one.
        Operand is a list of of non-negative integers.
        Operator list has at least one arg1, and arg2 list has at least two operands.

    """
    v1 = str(arg2[0])
    for v2, v3 in zip(arg1, arg2[1:]):
        v1 += v2 + str(v3)
    return eval(v1)
