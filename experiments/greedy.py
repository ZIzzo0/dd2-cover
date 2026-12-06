import sys, glob, os
sys.path.insert(0, ".")                       # so 'cover' is found when run from the repo root
from cover.parse import parse_file
from cover.match import matches_at
from cover.area import solve_area
from cover.library import LIBRARY

FILES = sorted(glob.glob("/Users/ziadtaher/option5_cover/tests/cover/visible/*.txt"))
FILES = sorted(glob.glob("/Users/ziadtaher/option5_cover/tests/cover/visible/*.txt")) + sorted(glob.glob("tests/cover/hidden/*.txt"))

# ---- Part 2: count the gates in a pattern --------------------------------

def gates(p):
    # A placeholder ('a', 'b', 'c') is a cell input, not a gate inside the cell.
    if isinstance(p, str):
        return 0
    # Otherwise this is one gate (INV or AND2) plus whatever sits under it.
    return 1 + sum(gates(child) for child in p[1:])


SIZE = {name: gates(pattern) for name, area, delay, pattern in LIBRARY}


# ---- Part 3: the greedy mapper -------------------------------------------

def greedy(nodes, root):

    # Start at the root, always take the biggest cell that fits there
    # (smaller area on a tie), then do the same at each of its node inputs.

    total = 0
    stack = [root]

    while stack:
        n = stack.pop()

        # each match is (name, area, delay, inputs)
        name, area, delay, ins = min(matches_at(n, nodes),
                                     key=lambda m: (-SIZE[m[0]], m[1]))
        total += area

        for i in ins:
            if i in nodes:                  # input pins need no cell
                stack.append(i)

    return total


# ---- Part 4: compare on every file ---------------------------------------

print(f"{'file':<24} {'dp':>5} {'greedy':>7}")
for f in FILES:
    nodes, arrival, inputs, root = parse_file(f)
    dp = solve_area(nodes, root)[0]
    gr = greedy(nodes, root)
    print(f"{os.path.basename(f):<24} {dp:>5} {gr:>7}")