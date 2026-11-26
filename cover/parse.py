# It turns a tree file( or text file) into Python data that the matcher and DP can use


def parse_file(path):
    nodes = {}      # name -> (type, children), e.g. "n1" -> ("AND2", ("a", "b"))
    arrival = {}    # input name -> arrival time (timing mode only)
    inputs = []     # primary inputs, in file order
    root = None

    for raw in open(path):

        # "Open the tree file and go through it one line at a time, calling the current line raw."

        tok = raw.split("#", 1)[0].split()   # drop the comment, then split on whitespace
        if not tok:                          # blank line or comment-only line
            continue 
        # "If there are no words left, because the line was blank or only a comment, skip it and go to the next line."

        

        if tok[0] == ".inputs":
            inputs += tok[1:]

            # "if this line starts with .inputs, take every word after it and add those names to my list of inputs"

        elif tok[0] == ".arrival":
            arrival[tok[1]] = int(tok[2])

            # "If this line starts with .arrival, take the input's name (second word) and its time (third word), turn the time into a number, and record when that input arrives."

        elif tok[0] == ".node":
            nodes[tok[1]] = (tok[2], tuple(tok[3:]))

            # "If this line starts with .node, take the node's name (second word), its type (third word) and its children (every word after that), and store them in the nodes dictionary under that name."

        elif tok[0] == ".root":
            root = tok[1]

            # "If this line starts with .root, remember the second word as the name of the node at the top of the tree."

    return nodes, arrival, inputs, root

# "When every line has been read, hand back the four things you collected: the nodes, the arrival times, the inputs and the root."