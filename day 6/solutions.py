import os
import sys
import math
from collections import deque

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import helpers as h

graph = h.load_as_strs(os.path.join(os.path.dirname(__file__), "input.txt"))

def build_graph(data):
    g = {}
    for d in data:
        n, e = d.split('-')
        edges = e.split(',')
        if n in g:
            g[n] += edges
        else:
            g[n] = edges
        for e in edges:
            if e in g:
                g[e] += [n]
            else:
                g[e] = [n]

    return g

def inspect_graph(g):
    if not g:
        return {}

    degrees = [len(neighbors) for neighbors in g.values()]
    max_degree = max(degrees)

    counts = {deg: 0 for deg in range(max_degree + 1)}
    for deg in degrees:
        counts[deg] += 1

    return counts

def bfs_distances(graph, start):
    distances = {start: 0}
    queue = deque([start])

    while queue:
        current = queue.popleft()
        for neighbor in graph.get(current, []):
            if neighbor not in distances:
                distances[neighbor] = distances[current] + 1
                queue.append(neighbor)

    return distances

def solution1(data):
    graph = build_graph(data)
    # print(inspect_graph(graph))
    # {0: 0, 1: 0, 2: 4, 3: 156, 4: 1521}
    # to verify the graph is a complete connected grid
    # must also be a square

    # do a BFS from each corner. corner has only 2 edges
    corners = [node for node, neighbors in graph.items() if len(neighbors) == 2]

    # Compute shortest-path distances from each of the 4 corners
    all_corner_dists = [bfs_distances(graph, c) for c in corners]

    # Centrepoint should be equidistant from all corners
    for node in graph:
        dists = [d[node] for d in all_corner_dists]
        if len(set(dists)) == 1:
            return node

    return 0


def orient(g, targets):
    """
    return the correctly oriented grid based on target coordinates
    """

    # build top edge from random corner
    corner = next(n for n, nbrs in g.items() if len(nbrs) == 2)
    row0 = [corner, g[corner][0]]
    seen = set(row0)
    while len(g[row0[-1]]) > 2:
        nxt = next(n for n in g[row0[-1]] if n not in seen and len(g[n]) <= 3)
        row0.append(nxt)
        seen.add(nxt)

    # fill remaining rows taking previous rows unvisted neighbours
    grid = [row0]
    while len(seen) < len(g):
        nxt_row = [next(n for n in g[u] if n not in seen) for u in grid[-1]]
        seen.update(nxt_row)
        grid.append(nxt_row)

    # 8 variations of rotation+flip
    def variants(arr):
        out = []
        cur = [r[:] for r in arr]
        for _ in range(4):
            out.append([r[:] for r in cur])
            out.append([r[::-1] for r in cur])
            cur = [list(col) for col in zip(*cur[::-1])]
        return out

    # check if targets in correct place
    for cand in variants(grid):
        pos = {cand[r][c]: (r, c) for r in range(len(cand)) for c in range(len(cand[0]))}
        r1, c1 = pos["1"]
        x1, y1 = targets["1"]

        # Map offsets (dr, dc) -> (dx, dy) using lights "2" and "3"
        dr2, dc2 = pos["2"][0] - r1, pos["2"][1] - c1
        dr3, dc3 = pos["3"][0] - r1, pos["3"][1] - c1
        dx2, dy2 = targets["2"][0] - x1, targets["2"][1] - y1
        dx3, dy3 = targets["3"][0] - x1, targets["3"][1] - y1
        
        #search based on offsets 
        for step_r in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            for step_c in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                if (
                    dr2 * step_r[0] + dc2 * step_c[0] == dx2
                    and dr2 * step_r[1] + dc2 * step_c[1] == dy2
                    and dr3 * step_r[0] + dc3 * step_c[0] == dx3
                    and dr3 * step_r[1] + dc3 * step_c[1] == dy3
                ):
                    # map coordinates for each cell
                    coords = {
                        node: (
                            x1 + (r - r1) * step_r[0] + (c - c1) * step_c[0],
                            y1 + (r - r1) * step_r[1] + (c - c1) * step_c[1],
                        )
                        for node, (r, c) in pos.items()
                    }
                    return cand, coords

    return grid, {}


def solution2(data):
    """
    Build the graph and correctly orient it, then get coords for requested ID
    """
    g = build_graph(data)
    targets = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
    grid, coords = orient(g, targets)
    return coords.get('2026')


if __name__ == "__main__":
    print(solution1(graph))
    print(solution2(graph))
    