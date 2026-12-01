import os
import sys
import math

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import helpers as h

input1 = h.load_as_ints(os.path.join(os.path.dirname(__file__), "input1.txt"))

def solution1(data):
    counts = {}
    for num in data:
        if num in counts:
            counts[num] += 1
        else:
            counts[num] = 1

    top_3 = sorted(counts, key=counts.get, reverse=True)[:3]
    return math.prod(top_3)

def solution2(data):
    counts = {}
    for num in data:
        if num in counts:
            counts[num] += 1
        else:
            counts[num] = 1

    top_3 = sorted(counts, key=counts.get, reverse=False)[:3]
    return math.prod(top_3)

if __name__ == "__main__":
    print(solution1(input1))
    print(solution2(input1))
    





