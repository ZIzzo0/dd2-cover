from cover.match import matches_at

# It finds the cheapest way (smallest total area) to cover the whole tree with library cells,
# working from the bottom of the tree up to the root


# "Bring in matches_at from match.py so we can ask which cells fit at each node."


def post_order(nodes, root):

    # Take the nodes dictionary and the root, and list the nodes so every child comes before its parent.

    order = []
    visited = set()
    stack = [(root, False)]

    # "Start with an empty order, an empty set of nodes already handled, and a stack holding the root, marked 'children not done yet'."

    while stack:
        n, children_done = stack.pop()

        # "Keep going while there is something on the stack: take the top item off."

        if n not in nodes or n in visited:
            continue

            
        if children_done:
            visited.add(n)
            order.append(n)

            
        else:
            stack.append((n, True))
            for child in nodes[n][1]:
                stack.append((child, False))

            
    return order



def solve_area(nodes, root):

    
    best = {}

    
    for node in post_order(nodes, root):

       
        candidates = []

        
        for name, area, delay, inputs in matches_at(node, nodes):

          
            total = area + sum(best[i][0] for i in inputs if i in nodes)

           
            child_sigs = [best[i][1] for i in inputs if i in nodes]
            sig = name + "(" + ",".join(sorted(child_sigs)) + ")"

           
            lines = [(name, node)]
            for i in inputs:
                if i in nodes:
                    lines += best[i][2]

            
            candidates.append((total, sig, lines))

           
        best[node] = min(candidates, key=lambda c: (c[0], c[1]))

        
    return best[root]

