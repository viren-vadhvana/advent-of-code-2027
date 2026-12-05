import os
import sys
import math
from collections import deque

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import helpers as h

instructions = h.load_as_splitby_space(os.path.join(os.path.dirname(__file__), "input.txt"))[0]



def transform(val, btn):
    if btn == "oct":
        return int(oct(val)[2:])
    
    elif btn == "bksp":
        if val < 10:
            return 0
        else:
            return val // 10
    
    elif "->" in btn:
        a, b = btn.split("->")
        return int(str(val).replace(a, b))
    
    elif btn.startswith("*"):
        a = int(btn[1:])
        return val * a
    
    elif btn.startswith("/"):
        a = int(btn[1:])
        return val // a
    
    else:
        if val == 0:
            return int(btn)
        return int(str(val) + btn)


def solution1(data):
    # Parse input
    buttons = [item.strip("[]") for item in data if item.strip()]
    
    # initialise with 0
    reachable = {0}
    
    for _ in range(3):
        next_reachable = set(reachable)  # Keep previously reached numbers
        for val in reachable:
            for btn in buttons:
                next_reachable.add(transform(val, btn))
        reachable = next_reachable
        
    return sum(reachable)

def transform_safe(val, btn):
    if btn == "oct":
        new_val = int(oct(val)[2:])
    
    elif btn == "bksp":
        if val < 10:
            new_val = 0
        else:
            new_val = val // 10
    
    elif "->" in btn:
        a, b = btn.split("->")
        new_val = int(str(val).replace(a, b))
    
    elif btn.startswith("*"):
        a = int(btn[1:])
        new_val = val * a
    
    elif btn.startswith("/"):
        a = int(btn[1:])
        new_val = val // a
    
    else:
        if val == 0:
            new_val = int(btn)
        new_val = int(str(val) + btn)    

    # ignore if >9999
    if new_val > 9999:
        return val
    return new_val

def solution2(data):
    buttons = [item.strip("[]") for item in data if item.strip()]

    visited = {0}
    queue = deque([0])

    # BFS to find all possible numbers in range
    while queue:
        curr = queue.popleft()
        for btn in buttons:
            nxt = transform_safe(curr, btn)
            if nxt not in visited:
                visited.add(nxt)
                queue.append(nxt)

    return sum(visited)

if __name__ == "__main__":
    print(solution1(instructions))
    print(solution2(instructions))
    