import sys, glob, itertools, os
sys.path.insert(0, ".")                       # so 'cover' is found when run from the repo root
from cover.parse import parse_file
from cover.match import matches_at
from cover.area import post_order

FILES = sorted(glob.glob("/Users/ziadtaher/option5_cover/tests/cover/visible/*.txt"))
FILES = sorted(glob.glob("/Users/ziadtaher/option5_cover/tests/cover/visible/*.txt")) + sorted(glob.glob("tests/cover/hidden/*.txt"))

# ---- Step 2 + 3: the timing DP, returning the whole table ----------------

def solve_delay_tables(nodes, root, arrival, pareto):

    # Same as solve_delay in cover/delay.py, but it hands back the whole
    # table (node -> {t: (area, sig, lines)}) instead of only the root's best.
    # With pareto=True, each node keeps only the entries worth keeping:
    # an entry survives only if it is cheaper than every faster entry.

    table = {}

    for n in post_order(nodes, root):

        t_n = {}

        for name, area, delay, ins in matches_at(n, nodes):

            options = []
            for i in ins:
                if i in nodes:
                    options.append([(t, a, s, l) for t, (a, s, l) in table[i].items()])
                else:
                    options.append([(arrival.get(i, 0), 0, None, [])])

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

        if pareto:
            # Go from fastest to slowest; keep an entry only if its
            # (area, sig) beats every faster entry kept before it.
            keep = {}
            best = None
            for t in sorted(t_n):
                if best is None or t_n[t][:2] < best:
                    keep[t] = t_n[t]
                    best = t_n[t][:2]
            t_n = keep

        table[n] = t_n

    return table


# ---- Step 4: compare both versions on every file -------------------------

print(f"{'file':<24} {'delay':>5} {'area':>5} {'delay(p)':>8} {'area(p)':>7} "
      f"{'entries':>7} {'entries(p)':>10}")

for f in FILES:
    nodes, arrival, inputs, root = parse_file(f)

    full = solve_delay_tables(nodes, root, arrival, False)
    pare = solve_delay_tables(nodes, root, arrival, True)

    d1 = min(full[root])
    d2 = min(pare[root])

    e1 = sum(len(v) for v in full.values())     # entries kept, over all nodes
    e2 = sum(len(v) for v in pare.values())

    print(f"{os.path.basename(f):<24} {d1:>5} {full[root][d1][0]:>5} "
          f"{d2:>8} {pare[root][d2][0]:>7} {e1:>7} {e2:>10}")