import os
import sys
import math

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import helpers as h

data = h.load_as_strs(os.path.join(os.path.dirname(__file__), "input.txt"))


def solution1(data, initial_value):
    """
    Simply work through instructions and return the final value in acc
    """
    acc = initial_value
    for i in data: 
        instruction = i.split(" ")
        if len(instruction) == 9: # conditional
            if instruction[-2] == "<":
                if acc < int(instruction[-1]):
                    if instruction[2] == "acc":
                        acc += int(instruction[4])
                    else:
                        acc = int(instruction[2])-acc
            if instruction[-2] == ">":
                if acc > int(instruction[-1]):
                    if instruction[2] == "acc":
                        acc += int(instruction[4])
                    else:
                        acc = int(instruction[2])-acc
                    
            
        elif len(instruction) == 5: 
            if instruction[2] == "acc":
                acc += int(instruction[4])
            else:
                acc = int(instruction[2])-acc
        else:
            return "err"

        
    return acc

def undo_op(low, high, tokens):
    """
    Reverse an operation on a range of values.
    """
    if tokens[2] == "acc":
        delta = int(tokens[4])
        return low - delta, high - delta

    k = int(tokens[2])
    return k - high, k - low

def undo_conditional(low, high, op, val, negated):
    """
    Reverse the effect of a conditional on a range of values.
    """
    if op == "<":
        g_low, g_high = None, val - 1
    elif op == ">":
        g_low, g_high = val + 1, None
    elif op == "<=":
        g_low, g_high = None, val
    elif op == ">=":
        g_low, g_high = val, None
    else:
        raise ValueError(f"err")

    if negated: # deal with false branch of ranges
        if g_high is not None:
            g_low, g_high = g_high + 1, None
        else:
            g_low, g_high = None, g_low - 1

    new_low = low
    if g_low is not None:
        new_low = max(low, g_low)

    new_high = high
    if g_high is not None:
        new_high = min(high, g_high)

    if new_low <= new_high:
        return (new_low, new_high)

    return None # return new ranges or none

def merge_ranges(ranges):
    """
    combines ranges
    """
    if not ranges:
        return []
    sorted_ranges = sorted(ranges)
    merged: list[tuple[int, int]] = [sorted_ranges[0]]
    for low, high in sorted_ranges[1:]:
        prev_low, prev_high = merged[-1]
        if low <= prev_high + 1:
            merged[-1] = (prev_low, max(prev_high, high))
        else:
            merged.append((low, high))
    return merged

def solution2(data, initial_value):
    """
    Trace instructions backwards. 
    directly undo simple operations
    conditional operations are split into true and false branches
    ranges are merged for efficiency and correctness
    returns sum of numbers in interval
    """
    ranges: list[tuple[int, int]] = [(initial_value, initial_value)]

    for line in reversed(data):
        instruction = line.split(" ")

        if len(instruction) == 5: #simple undo
            ranges = [undo_op(a, b, instruction) for a, b in ranges]

        # conditional undo
        elif len(instruction) == 9 and instruction[5] == "if": #conditional operations
            cmp_op = instruction[7]
            threshold = int(instruction[8])
            next_ranges: list[tuple[int, int]] = []

            for a, b in ranges:
                # assume condition was true. Undo op and check feasibility.
                inv_low, inv_high = undo_op(a, b, instruction)
                true_branch = undo_conditional(
                    inv_low, inv_high, cmp_op, threshold, negated=False
                )
                if true_branch is not None:
                    next_ranges.append(true_branch)

                # assume condition was false and value was unchanged. Check opposite condition on a,b
                false_branch = undo_conditional(
                    a, b, cmp_op, threshold, negated=True
                )
                if false_branch is not None:
                    next_ranges.append(false_branch)

            ranges = merge_ranges(next_ranges)

        else:
            return "err"

    ranges = merge_ranges(ranges)

    # return sum of intervals
    return sum(b - a + 1 for (a, b) in ranges)
    
if __name__ == "__main__":
    print(solution1(data, 2026))
    print(solution2(data, 2026))
