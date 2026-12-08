"""HumanEval/142 (renamed variant of sum_squares)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """"
    This function will take a list of integers. For all entries in the list, the function shall square the integer entry if its index is a 
    multiple of 3 and will cube the integer entry if its index is a multiple of 4 and not a multiple of 3. The function will not 
    change the entries in the list whose indexes are not a multiple of 3 or 4. The function shall then return the sum of all entries. 
    
    Examples:
    For arg1 = [1,2,3] the output should be 6
    For arg1 = []  the output should be 0
    For arg1 = [-1,-5,2,-1,-5]  the output should be -126
    """
    v1 = []
    for v2 in range(len(arg1)):
        if v2 % 3 == 0:
            v1.append(arg1[v2] ** 2)
        elif v2 % 4 == 0 and v2 % 3 != 0:
            v1.append(arg1[v2] ** 3)
        else:
            v1.append(arg1[v2])
    return sum(v1)
