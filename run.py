#!/usr/bin/env python3


from cover.parse import parse_file
# connecting parse.py with run.py

import sys

def main(argv):

    if len(argv) < 2:
        sys.exit("usage: run.py map|delay FILE  |  run.py draw FILE MAPPING")
    cmd, path = argv[0], argv[1]

    if cmd == "map":

        tree = parse_file(path)
        print(tree, file=sys.stderr) # for debugging, to be removed latter
        sys.exit("map: not implemented yet")

    elif cmd == "delay":

        sys.exit("delay: not implemented yet")

    elif cmd == "draw":

        sys.exit("draw: not implemented yet")

    else:
        sys.exit(f"unknown command {cmd}")


if __name__ == "__main__":
    
    main(sys.argv[1:])