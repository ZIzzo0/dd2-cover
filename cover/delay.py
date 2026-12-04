import itertools

from cover.match import matches_at
from cover.area import post_order


def solve_delay(nodes, root, arrival):
    # For every node, keep one best cover per possible arrival time t:
    #   table[node] = {t: (area, sig, lines)}
    # Among covers with the same t, the smaller (area, sig) wins.

    table = {}

    for n in post_order(nodes, root):

        t_n = {}

        for name, area, delay, ins in matches_at(n, nodes):

            # One list of options per cell input:
            # a node offers every (t, area, sig, lines) it kept,
            # an input pin offers exactly one option (its arrival time, no area).
            options = []
            for i in ins:
                if i in nodes:
                    options.append([(t, a, s, l) for t, (a, s, l) in table[i].items()])
                else:
                    options.append([(arrival.get(i, 0), 0, None, [])])

            # Try every way of picking one option per input.
            for combo in itertools.product(*options):

                t = delay + max(c[0] for c in combo)
                total = area + sum(c[1] for c in combo)

                subs = [c for c in combo if c[2] is not None]   # node inputs only
                sig = name + "(" + ",".join(sorted(c[2] for c in subs)) + ")"

                lines = [(name, n)]
                for c in subs:
                    lines += c[3]

                if t not in t_n or (total, sig) < t_n[t][:2]:
                    t_n[t] = (total, sig, lines)

        table[n] = t_n

    d = min(table[root])
    return d, table[root][d]