# Experiments

Two alternatives to my main mapper, compared on the 6 public and 4 hidden test trees.
Run each script from the repository root.

## 1. Greedy, largest pattern first (`greedy.py`)

At each node, take the matching cell that covers the most gates (ties: smaller area),
then continue into its inputs. No dynamic programming.

    python3 experiments/greedy.py

| File | DP area | Greedy area |
|---|---:|---:|
| aoi21 | 4 | 4 |
| late | 11 | 14 |
| nand2 | 3 | 3 |
| nor2 | 3 | 3 |
| notxor | 13 | 13 |
| xor2 | 8 | 8 |
| adder (hidden) | 22 | 22 |
| dmix (hidden) | 34 | 37 |
| mixed (hidden) | 25 | 27 |
| tie (hidden) | 15 | 15 |

Greedy is never better than the DP and is worse on 3 of 10 trees: a big cell
at the top can force expensive cells below, and greedy never looks back.

## 2. Pareto pruning in timing mode (`pareto.py`)

After each node's table is filled, drop any entry that is slower and no smaller
than a faster entry (compared on area, then signature).

    python3 experiments/pareto.py

| File | Delay | Area | Delay (Pareto) | Area (Pareto) | Entries | Entries (Pareto) |
|---|---:|---:|---:|---:|---:|---:|
| aoi21 | 2 | 4 | 2 | 4 | 8 | 4 |
| late | 8 | 14 | 8 | 14 | 24 | 11 |
| nand2 | 1 | 3 | 1 | 3 | 3 | 2 |
| nor2 | 2 | 3 | 2 | 3 | 4 | 3 |
| notxor | 3 | 13 | 3 | 13 | 15 | 9 |
| xor2 | 3 | 8 | 3 | 8 | 17 | 8 |
| adder (hidden) | 5 | 22 | 5 | 22 | 53 | 20 |
| dmix (hidden) | 8 | 39 | 8 | 39 | 125 | 48 |
| mixed (hidden) | 6 | 25 | 6 | 25 | 31 | 15 |
| tie (hidden) | 5 | 15 | 5 | 15 | 40 | 16 |

Same delay and area on all 10 trees, with 57% fewer entries (320 → 136).