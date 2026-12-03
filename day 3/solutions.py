import os
import sys
import math
from itertools import combinations

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import helpers as h

grid = h.load_as_2d_chars(os.path.join(os.path.dirname(__file__), "input.txt"))


def solution1(data):
    """
    Approach: 
    - find indices of trees and use that to compile pairs. 
    - check difference and if there's a matching pair on the respective row. 
    - if yes, then square
    """
    total = 0
    grid = {}
    for i, row in enumerate(data):
        trees = set()
        for j, space in enumerate(row):
            if space == '#':
                trees.add(j)
        
        # calculate all corner pairs based on indices
        pairs = set(combinations(sorted(trees), 2))
        grid[i] = pairs     

    # print(grid)

    for row in grid: 
        for a,b in grid[row]:
            diff = b-a
            if row+diff in grid:
                if (a,b) in grid[(row+diff)]: 
                    total += 1


    return total

def solution2(data):
    total = 0
    trees = set()
    for i, row in enumerate(data):
        for j, space in enumerate(row):
            if space == '#':
                trees.add((i,j))


    tree_list = list(trees)

    for r1, c1 in tree_list:
        for r2, c2 in tree_list:
            if (r1, c1) == (r2, c2):
                continue

            # calculate vector difference
            dr = r2 - r1
            dc = c2 - c1

            # calculate offset for mirror points
            pr = dc
            pc = -dr

            c3 = (r1 + pr, c1 + pc)
            c4 = (r2 + pr, c2 + pc)

            # check if mirror points are valid 
            if c3 in trees and c4 in trees:
                total += 1

    # Each square has 4 directed edges, so it is counted 4 times
    return total // 4 # TODO: find a way to not do 4x the work


def solution2_optimised(data):
    if not data or not data[0]:
        return 0

    rows = len(data)
    cols = len(data[0])
    trees = set()

    for r, row in enumerate(data):
        for c, space in enumerate(row):
            if space == "#":
                trees.add((r, c))

    tree_list = list(trees)
    num_trees = len(tree_list)
    total = 0

    for i in range(num_trees):
        r1, c1 = tree_list[i]

        for j in range(i + 1, num_trees):
            r2, c2 = tree_list[j]

            dr = r2 - r1
            dc = c2 - c1

            # ignore if outside grid 
            if abs(dr) >= rows or abs(dc) >= cols:
                continue

            # calculate points together
            r3, c3 = r1 + dc, c1 - dr
            r4, c4 = r2 + dc, c2 - dr

            # check valid bounds before searching
            if (
                0 <= r3 < rows
                and 0 <= c3 < cols
                and 0 <= r4 < rows
                and 0 <= c4 < cols
                and (r3, c3) in trees
                and (r4, c4) in trees
            ):
                total += 1

            r5, c5 = r1 - dc, c1 + dr
            r6, c6 = r2 - dc, c2 + dr

            if (
                0 <= r5 < rows
                and 0 <= c5 < cols
                and 0 <= r6 < rows
                and 0 <= c6 < cols
                and (r5, c5) in trees
                and (r6, c6) in trees
            ):
                total += 1

    return total // 4

if __name__ == "__main__":
    print(solution1(grid))
    print(solution2(grid))
    print(solution2_optimised(grid))