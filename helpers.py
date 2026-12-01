import re
import os

def load_as_ints(file):
    return [int(line) for line in open(file, "r").read().splitlines()]
