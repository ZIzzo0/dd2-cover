from cover.library import LIBRARY

# match.py will help with answering the question:  
# "does this library cell fit the circuit at this exact spot, 
# and if it does, what plugs into its inputs?"

# since the tree file describes the circuit using only AND2 and INV gates
# parse.py turns them into a dictionary


# and match.py should check whether a library cell's pattern fits the circuit
# at a given node, by walking down both trees together and comparing gate types.
# when it reaches a placeholder (a, b, c) it records which real signal the
# placeholder landed on. it returns a list of every way the cell can fit
# (an empty list means it doesn't fit), so we know what to wire into each
# input of the cell.


# sig   : the name of a signal in the subject tree (a node name or an input)
# nodes : name -> (type, children), as returned by parse_file
# bind  : placeholder -> signal name, the bindings made so far

# Returns a list of every complete binding that makes p fit at sig.
# An empty list means "no match"





def match(p, sig, nodes, bind=None):

    # takes as arguments: 
    # pattern p, a signal name sig from the circuit
    # the nodes dictionary from parse.py, and the bindings made so far

    if bind is None:
        bind = {}

         # If no bindings were given, start with an empty dictionary


    if isinstance(p, str):                      # placeholder

         # If the pattern is just a word like 'a' or 'b',
         # it is a placeholder, so it can stand for any signal

        if p in bind:

            return [bind] if bind[p] == sig else []
        
        return [{**bind, p: sig}]

    if sig not in nodes or nodes[sig][0] != p[0]:

        return []

    kids = nodes[sig][1]

    if p[0] == "INV":
        
        return match(p[1], kids[0], nodes, bind)

    results = []                                # AND2: try both orders
    for x, y in [(kids[0], kids[1]), (kids[1], kids[0])]:

        for b in match(p[1], x, nodes, bind):

            results.extend(match(p[2], y, nodes, b))

    return results



def matches_at(node, nodes):

    # "Take one node of the circuit and the nodes dictionary,
    # and find every library cell that fits there."

    found = []
    seen = set()

     # "Start an empty list for the cells that fit, 
     # and an empty set to remember which ones we've already added."

    for name, area, delay, pattern in LIBRARY:

        for binding in match(pattern, node, nodes, {}):

            inputs = sorted(set(binding.values()))
            
            if (name, tuple(inputs)) in seen:
                continue
            
            seen.add((name, tuple(inputs)))
            found.append((name, area, delay, inputs))

    return found