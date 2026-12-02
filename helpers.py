import re
import os

def load_as_ints(file):
    return [int(line) for line in open(file, "r").read().splitlines()]

def load_as_chars(file):
    return list(c for c in open(file, "r").read())
    
def load_as_str(file):
    return open(file, "r").read()