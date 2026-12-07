import os
import sys
from fractions import Fraction
from z3 import Or, Real, Solver, sat


sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import helpers as h

instructions = h.load_as_strs(os.path.join(os.path.dirname(__file__), "input.txt"))

locations = {} # {point: (x,y)}
midpoints = {} # {point: {point1, point2}}
offsets = {} # {point: [anchor_point, x_offset, y_offset]}

def parse_instructions(data): # cba for re here
    """
    map raw data into the three dicts
    """
    for instruction in data:
        parts = instruction.split(" ")
        if parts[2] == "at":
            x,y = parts[3].split(",")
            locations[parts[0]] = (int(x),int(y))

        elif parts[2] == "between":
            parts = instruction.split(" ")
            midpoints[parts[0]] = (parts[3], parts[5])

        else: 
            parts = instruction.split(" ")
            x,y = parts[2].split(",")
            anchor = parts[4]
            offsets[parts[0]] = [anchor, int(x), int(y)]

    return 1


def locate(point):
    """
    recursively locate a point based on the given instructions
    requires instructions to resolve to base case!!!
    """
    # base case: we know the location so return it
    if point in locations:
        return locations[point]

    # case 1: calculate the midpoint using the located points and update the locations map
    if point in midpoints:
        (p1, p2) = midpoints[point]
        (x1, y1) = locate(p1)
        (x2, y2) = locate(p2)
        x3 = (x1 + x2) // 2
        y3 = (y1 + y2) // 2
        locations[point] = (x3,y3)
        return locations[point]
    
    # case 2: locate anchor points and use offsets to calculate point locations
    if point in offsets:
        [l,x_off,y_off] = offsets[point]
        (x, y) = locate(l)
        locations[point] = (int(x)+x_off, int(y)+y_off)
        return locations[point]

    # error handling
    raise ValueError(f"Missing rule for {point!r}")


def solution1(data):
    """
    irrelevant instructions contained in data so need to work backwards
    use recursion and memoisation to cache locations
    """
    return locate("SHOVEL")

# def precompute():
#     """
#     unlikely to work but test if precomputing the locations of all points first works
#     """
#     while True:
#         start_size = len(locations)

#         for mid, (a, b) in midpoints.items():
#             if mid not in locations and a in locations and b in locations:
#                 ax, ay = locations[a]
#                 bx, by = locations[b]
#                 locations[mid] = ((ax + bx) // 2, (ay + by) // 2)
#             elif a not in locations and mid in locations and b in locations:
#                 mx, my = locations[mid]
#                 bx, by = locations[b]
#                 locations[a] = (2 * mx - bx, 2 * my - by)
#             elif b not in locations and mid in locations and a in locations:
#                 mx, my = locations[mid]
#                 ax, ay = locations[a]
#                 locations[b] = (2 * mx - ax, 2 * my - ay)

#         for point, (src, dx, dy) in offsets.items():
#             if point not in locations and src in locations:
#                 sx, sy = locations[src]
#                 locations[point] = (sx + dx, sy + dy)
#             elif src not in locations and point in locations:
#                 tx, ty = locations[point]
#                 locations[src] = (tx - dx, ty - dy)

#         if len(locations) == start_size:
#             break


# def _to_number(z3_val):
#     frac = Fraction(z3_val.as_decimal(20).rstrip("?"))
#     return frac.numerator if frac.denominator == 1 else float(frac)


def locate_solver(point, instructions):
    """
    Uses z3 solver with a map of points and their (x,y) vars. 
    Instructions are used to create constraints
    """
    solver = Solver()
    coords = {}
    constraints = []

    # creates a pair of Z3 Real vars for any given point
    def xy(name):
        if name not in coords:
            coords[name] = (Real(f"{name}_x"), Real(f"{name}_y"))
        return coords[name]

    ## Parse every instruction line into Z3 equations.
    for raw in instructions:
        tokens = raw.strip().split()

        lhs_name = tokens[0]
        lx, ly = xy(lhs_name)

        # "<lhs> is at <x>,<y>"
        if len(tokens) == 4 and tokens[1] == "is" and tokens[2] == "at":
            x_str, y_str = tokens[3].split(",")
            constraints.append(lx == float(x_str))
            constraints.append(ly == float(y_str))

        # <lhs> is between <a> and <b>. Uses 2 * lhs = a + b instead of (a + b) / 2 to avoid integer model issues
        elif (
            len(tokens) == 6
            and tokens[1] == "is"
            and tokens[2] == "between"
            and tokens[4] == "and"
        ):
            ax, ay = xy(tokens[3])
            bx, by = xy(tokens[5])
            constraints.append(2 * lx == ax + bx)
            constraints.append(2 * ly == ay + by)

        # "<lhs> is <dx>,<dy> from <src>"
        elif len(tokens) == 5 and tokens[1] == "is" and tokens[3] == "from":
            dx_str, dy_str = tokens[2].split(",")
            sx, sy = xy(tokens[4])
            constraints.append(lx == sx + float(dx_str))
            constraints.append(ly == sy + float(dy_str))

        else:
            raise ValueError(f"Unrecognized instruction: {raw!r}")

    # add constraints to model
    solver.add(constraints)
    if solver.check() != sat:
        raise ValueError("Constraints are unsatisfiable")

    # solve model based on contraints and target value
    model = solver.model()
    tx, ty = xy(point)
    x_val = model.eval(tx, model_completion=True)
    y_val = model.eval(ty, model_completion=True)

    # Checks uniqueness
    solver.push()
    solver.add(Or(tx != x_val, ty != y_val))
    is_unique = solver.check() != sat
    solver.pop()

    return (x_val, y_val), is_unique

def solution2(data):
    """
    X doesn't resolve to a base case so requires a set of simultaneous equations to calcluate positions
    """
    return locate_solver('X', data)

if __name__ == "__main__":
    parse_instructions(instructions)
    print(solution1(instructions))
    # precompute()
    print(solution2(instructions))
    


    