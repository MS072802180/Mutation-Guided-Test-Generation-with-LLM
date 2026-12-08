"""HumanEval/67 (renamed variant of fruit_distribution)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1, arg2):
    """
    In this task, you will be given a string that represents a number of apples and oranges 
    that are distributed in a basket of fruit this basket contains 
    apples, oranges, and mango fruits. Given the string that represents the total number of 
    the oranges and apples and an integer that represent the total number of the fruits 
    in the basket return the number of the mango fruits in the basket.
    for examble:
    solve("5 apples and 6 oranges", 19) ->19 - 5 - 6 = 8
    solve("0 apples and 1 oranges",3) -> 3 - 0 - 1 = 2
    solve("2 apples and 3 oranges", 100) -> 100 - 2 - 3 = 95
    solve("100 apples and 1 oranges",120) -> 120 - 100 - 1 = 19
    """
    v1 = list()
    for v2 in arg1.split(' '):
        if v2.isdigit():
            v1.append(int(v2))
    return arg2 - sum(v1)
