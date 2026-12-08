"""HumanEval/148 (renamed variant of bf)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1, arg2):
    """
    There are eight planets in our solar system: the closerst to the Sun 
    is Mercury, the next one is Venus, then Earth, Mars, Jupiter, Saturn, 
    Uranus, Neptune.
    Write a function that takes two planet names as strings arg1 and arg2. 
    The function should return a tuple containing all planets whose orbits are 
    located between the orbit of arg1 and the orbit of arg2, sorted by 
    the proximity to the sun. 
    The function should return an empty tuple if arg1 or arg2
    are not correct planet names. 
    Examples
    solve("Jupiter", "Neptune") ==> ("Saturn", "Uranus")
    solve("Earth", "Mercury") ==> ("Venus")
    solve("Mercury", "Uranus") ==> ("Venus", "Earth", "Mars", "Jupiter", "Saturn")
    """
    v1 = ('Mercury', 'Venus', 'Earth', 'Mars', 'Jupiter', 'Saturn', 'Uranus', 'Neptune')
    if arg1 not in v1 or arg2 not in v1 or arg1 == arg2:
        return ()
    v2 = v1.index(arg1)
    v3 = v1.index(arg2)
    if v2 < v3:
        return v1[v2 + 1:v3]
    else:
        return v1[v3 + 1:v2]
