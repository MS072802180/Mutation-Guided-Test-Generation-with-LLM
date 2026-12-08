"""HumanEval/23: strlen

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Module = task prompt + canonical solution."""


def strlen(string: str) -> int:
    """ Return length of given string
    >>> strlen('')
    0
    >>> strlen('abc')
    3
    """
    return len(string)
