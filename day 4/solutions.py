import os
import sys
import math

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import helpers as h

barcodes = h.load_as_strs(os.path.join(os.path.dirname(__file__), "input.txt"))
barcode = h.load_as_str(os.path.join(os.path.dirname(__file__), "input.txt"))

def solution1(data):
    total = 0
    for line in data:
        barcode = line.strip()
        n = len(barcode)
        if n == 0:
            continue

        chosen_k = n # fallback to n if no repeating patterns found
        for k in range(1, n + 1): # find minimal number of instructions.
            # assume true until proven invalid
            valid = True
            for r in range(k):
                expected = None
                for i in range(r, n, k):
                    ch = barcode[i]
                    if ch == "?": # ignore wildcards
                        continue
                    if expected is None:
                        expected = ch # record colour once pattern emerges
                    elif ch != expected:
                        valid = False
                        break
                if not valid:
                    break
            if valid:
                chosen_k = k
                break

        total += chosen_k

    return total


def solution2(data):
    return solution1([data])

if __name__ == "__main__":
    print(solution1(barcodes))
    print(solution2(barcode))
    