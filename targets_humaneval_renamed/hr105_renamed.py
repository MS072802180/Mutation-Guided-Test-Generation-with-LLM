"""HumanEval/105 (renamed variant of by_length)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """
    Given an array of integers, sort the integers that are between 1 and 9 inclusive,
    reverse the resulting array, and then replace each digit by its corresponding name from
    "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine".

    For example:
      arg1 = [2, 1, 1, 4, 5, 8, 2, 3]   
            -> sort arg1 -> [1, 1, 2, 2, 3, 4, 5, 8] 
            -> reverse arg1 -> [8, 5, 4, 3, 2, 2, 1, 1]
      return ["Eight", "Five", "Four", "Three", "Two", "Two", "One", "One"]
    
      If the array is empty, return an empty array:
      arg1 = []
      return []
    
      If the array has any strange number ignore it:
      arg1 = [1, -1 , 55] 
            -> sort arg1 -> [-1, 1, 55]
            -> reverse arg1 -> [55, 1, -1]
      return = ['One']
    """
    v1 = {1: 'One', 2: 'Two', 3: 'Three', 4: 'Four', 5: 'Five', 6: 'Six', 7: 'Seven', 8: 'Eight', 9: 'Nine'}
    v2 = sorted(arg1, reverse=True)
    v3 = []
    for v4 in v2:
        try:
            v3.append(v1[v4])
        except:
            pass
    return v3
