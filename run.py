#!/usr/bin/env python3


from cover.parse import parse_file
# connecting parse.py with run.py

from cover.area import solve_area

from cover.delay import solve_delay

from cover.draw import draw_svg

import sys

def main(argv):

    if len(argv) < 2:
        sys.exit("usage: run.py map|delay FILE  |  run.py draw FILE MAPPING")
    cmd, path = argv[0], argv[1]

    if cmd == "map":


        nodes, arrival, inputs, root = parse_file(path)
        total, sig, lines = solve_area(nodes, root)
        print(f"AREA {total}")
        for line in sorted(f"{cell} {node}" for cell, node in lines): print(line)
        

        

    elif cmd == "delay":

        nodes, arrival, inputs, root = parse_file(path)
        d, (total, sig, lines) = solve_delay(nodes, root, arrival)
        print(f"DELAY {d}")
        print(f"AREA {total}")
        for line in sorted(f"{cell} {node}" for cell, node in lines):
             print(line)

    elif cmd == "draw":

        print(draw_svg(argv[1], argv[2]))

    else:
        sys.exit(f"unknown command {cmd}")


if __name__ == "__main__":
    
    main(sys.argv[1:])