import os
import sys
import math

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import helpers as h

instructions = h.load_as_strs(os.path.join(os.path.dirname(__file__), "input.txt"))

locations = {}
midpoints = {}
offsets = {}

def parse_instructions(data): # cba for re here
    for instruction in data:
        parts = instruction.split(" ")
        print(parts)
        if parts[2] == "at":
            x,y = parts[3].split(",")
            locations[parts[0]] = (int(x),int(y))

        elif parts[2] == "between":
            parts = instruction.split(" ")
            midpoints[parts[0]] = (parts[3], parts[5])

        else: 
            parts = instruction.split(" ")
            x,y = parts[2].split(",")
            offsets[parts[0]] = [parts[4], int(x), int(y)]

    return 1


def locate(thing):
    if thing in locations:
        return locations[thing]

    if thing in midpoints:
        (p1, p2) = midpoints[thing]
        (x1, y1) = locate(p1)
        (x2, y2) = locate(p2)
        x3 = (x1 + x2) // 2
        y3 = (y1 + y2) // 2
        locations[thing] = (x3,y3)
        return locations[thing]
    
    if thing in offsets:
        [l,x_off,y_off] = offsets[thing]
        (x, y) = locate(l)
        locations[thing] = (int(x)+x_off, int(y)+y_off)
        return locations[thing]


def solution1(data):
    """
    irrelevant instructions contained in data so need to work backwards
    use recursion and memoisation to cache locations
    """
    return locate("SHOVEL")

def solution2(data):
    return locate("X")
    
if __name__ == "__main__":
    parse_instructions(instructions)
    print(solution1(instructions))
    print(solution2(instructions))
    