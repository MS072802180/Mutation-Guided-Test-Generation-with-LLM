"""HumanEval/159 (renamed variant of eat)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1, arg2, arg3):
    """
    You're a hungry rabbit, and you already have eaten a certain arg1 of carrots,
    but now you arg2 to solve more carrots to complete the day's meals.
    you should return an array of [ total arg1 of eaten carrots after your meals,
                                    the arg1 of carrots left after your meals ]
    if there are not enough arg3 carrots, you will solve all arg3 carrots, but will still be hungry.
    
    Example:
    * solve(5, 6, 10) -> [11, 4]
    * solve(4, 8, 9) -> [12, 1]
    * solve(1, 10, 10) -> [11, 0]
    * solve(2, 11, 5) -> [7, 0]
    
    Variables:
    @arg1 : integer
        the arg1 of carrots that you have eaten.
    @arg2 : integer
        the arg1 of carrots that you arg2 to solve.
    @arg3 : integer
        the arg1 of arg3 carrots thet exist in stock
    
    Constrain:
    * 0 <= arg1 <= 1000
    * 0 <= arg2 <= 1000
    * 0 <= arg3 <= 1000

    Have fun :)
    """
    if arg2 <= arg3:
        return [arg1 + arg2, arg3 - arg2]
    else:
        return [arg1 + arg3, 0]
