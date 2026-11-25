#!/usr/bin/env python3

import sys

def main(argv):

    if len(argv) < 2:
        sys.exit("usage: run.py map|delay FILE  |  run.py draw FILE MAPPING")
    cmd, path = argv[0], argv[1]

    if cmd == "map":

        sys.exit("map: not implemented yet")

    elif cmd == "delay":

        sys.exit("delay: not implemented yet")

    elif cmd == "draw":

        sys.exit("draw: not implemented yet")

    else:
        sys.exit(f"unknown command {cmd}")


if __name__ == "__main__":
    
    main(sys.argv[1:])