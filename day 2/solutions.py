import os
import sys
import math

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import helpers as h

input1 = h.load_as_str(os.path.join(os.path.dirname(__file__), "input1.txt"))
input2 = h.load_as_chars(os.path.join(os.path.dirname(__file__), "input1.txt"))



def solution1(data):
    path = ['r', 'o', 'y', 'g', 'b', 'v']
    pos = 0
    total = 0
    step = 0
    
    for c in data:
        # print(c)
        new_pos = path.index(c)
        # print(pos, new_pos)

        if new_pos > pos:
           step = new_pos - pos

        elif new_pos < pos:
            step = len(path) - pos + new_pos

        else:
            step = len(path) 
        
        # print(step)
        # print()
        total += step
        pos = new_pos
    
    return total

def solution2(data):
    largest = ['r', 'v', 'b', 'g', 'y', 'o'] # slightly cheating but whatevs
    order = {ch: i for i, ch in enumerate(largest)}
    longest_path = sorted(data, key=order.__getitem__)
    
    return solution1(longest_path)




if __name__ == "__main__":
    print(solution1(input1))
    print(solution2(input2))
    
