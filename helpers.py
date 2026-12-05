import re
import os

def load_as_ints(file):
    """
    returns a list of integers. 

    1
    2
    3

    becomes 

    [1, 2, 3]
    """
    return [int(line) for line in open(file, "r").read().splitlines()]

def load_as_chars(file):
    """returns a list of characters
    
    a
    b
    c
    
    becomes
    
    ['a', 'b', 'c']
    """
    return list(c for c in open(file, "r").read())
    
def load_as_str(file):
    """
    returns as a single string
    """
    with open(file, "r") as f:
        return "".join(f.read().splitlines())


def load_as_2d_chars(file):
    """
    returns a 2d array
    
    abc
    cde
    
    becomes
    
    [['a', 'b', 'c'], ['c', 'd', 'e']]
    """
    with open(file, "r") as f:
        return [list(line) for line in f.read().splitlines()]
    
def load_as_strs(file):
    """
    returns a list of strings

    abba
    bde
    cde
    
    becomes

    ['abba', 'bde', 'cde']
    """
    with open(file, "r") as f:
        return f.read().splitlines()
    
def load_as_splitby_space(file):
    """
    returns a list of strings split by space

    a b c
    d e f

    becomes

    [['a', 'b', 'c'], ['d', 'e', 'f']]
    """
    with open(file, "r") as f:
        return [line.split() for line in f.read().splitlines()]
    