from xml.sax.saxutils import escape

from cover.library import LIBRARY
from cover.match import match
from cover.parse import parse_file


# Look up a cell's pattern by its name, e.g. PATTERNS["NAND2"]
PATTERNS = {name: pattern for name, area, delay, pattern in LIBRARY}


# One colour per cell type. All dark enough for white text on top.
COLOURS = {
    "INV":   "#475569",   # slate
    "AND2":  "#0f766e",   # teal
    "NAND2": "#1d5fd1",   # blue
    "NOR2":  "#a16207",   # mustard
    "NAND3": "#7c3aed",   # violet
    "AOI21": "#be123c",   # rose
    "OAI21": "#15803d",   # green
    "XNOR2": "#c2410c",   # orange
    "XOR2":  "#86198f",   # purple
}
UNCOVERED = "#e5e7eb"     # a node no cell claims (only if the mapping is incomplete)
GREY = "#9ca3af"          # thin lines between different cells, input circles


def covered(p, sig, nodes):

    # Return the list of circuit nodes that pattern p swallows
    # when the cell is placed at signal sig.

    if isinstance(p, str):
        # A placeholder is one of the cell's inputs: whatever sits there
        # belongs to some other cell (or is a primary input), not this one.
        return []

    if sig not in nodes or nodes[sig][0] != p[0]:
        raise ValueError(f"{p[0]} does not fit at {sig}")

    kids = nodes[sig][1]

    if p[0] == "INV":
        return [sig] + covered(p[1], kids[0], nodes)

    # AND2: the pattern may line up with the children in either order,
    # so use the first order that really matches (same check as match.py).
    for x, y in [(kids[0], kids[1]), (kids[1], kids[0])]:
        if any(match(p[2], y, nodes, b) for b in match(p[1], x, nodes)):
            return [sig] + covered(p[1], x, nodes) + covered(p[2], y, nodes)

    raise ValueError(f"AND2 pattern does not fit at {sig}")


def read_mapping(path):

    # Read the output of "run.py map" (or "run.py delay").
    #
    # Returns (area, delay, cells):
    #   area  : the number on the AREA line (None if missing)
    #   delay : the number on the DELAY line (None if missing)
    #   cells : list of (cell, root node) pairs, in file order
    #
    # Working out which cell owns which node needs the circuit,
    # so draw_svg does that with covered().

    area = None
    delay = None
    cells = []

    for raw in open(path):
        tok = raw.split("#", 1)[0].split()
        if not tok:
            continue

        if tok[0] == "AREA":
            area = int(tok[1])
        elif tok[0] == "DELAY":
            delay = int(tok[1])
        else:
            if tok[0] not in PATTERNS:
                raise ValueError(f"unknown cell {tok[0]} in {path}")
            cells.append((tok[0], tok[1]))      # e.g. ("NAND2", "n2")

    return area, delay, cells


def layout(nodes, root):

    # Give every box (node) and circle (input) a grid position.
    # Root at the top (y = 0), inputs at the bottom, leaves spread left to right,
    # each parent centred above its children.
    #
    # Returns a list of (signal, x, y, parent), where parent is the index of the
    # parent's entry in the same list (None for the root).
    # An input used twice gets two entries, so the picture stays a tree.

    pos = []
    leaf_count = 0

    def walk(sig, depth, parent):
        nonlocal leaf_count

        # Reserve this entry's slot first, so the children can point at it.
        me = len(pos)
        pos.append(None)

        if sig not in nodes:                    # input pin: next free column
            x = leaf_count
            leaf_count += 1
        else:
            xs = [walk(child, depth + 1, me) for child in nodes[sig][1]]
            x = sum(xs) / len(xs)               # sit above the children

        pos[me] = (sig, x, depth, parent)
        return x

    walk(root, 0, None)
    return pos


def draw_svg(tree_path, mapping_path):

    nodes, arrival, inputs, root = parse_file(tree_path)
    area, delay, cells = read_mapping(mapping_path)

    # Which cell (by its index in cells) covers each node.
    owner = {}
    for k, (cell, r) in enumerate(cells):
        for n in covered(PATTERNS[cell], r, nodes):
            owner[n] = k

    pos = layout(nodes, root)

    # ---- sizes --------------------------------------------------------------
    # Boxes are wide enough for the longest "name TYPE" label (about 6.6 px
    # per character at font-size 11), and the columns are a little wider.
    labels = {s: f"{s} {nodes[s][0]}" for s, _, _, _ in pos if s in nodes}
    box_w = max([64] + [len(t) * 6.6 + 12 for t in labels.values()])
    box_h = 24
    r_in = 12                                   # input circle radius
    sx = max(80, box_w + 16)                    # column spacing
    sy = 80                                     # row spacing

    leaves = 1 + max(x for _, x, _, _ in pos)
    depth = max(y for _, _, y, _ in pos)

    used = []                                   # cell types used, first-seen order
    for cell, _ in cells:
        if cell not in used:
            used.append(cell)
    legend_w = sum(18 + len(c) * 7 + 16 for c in used)

    margin = 20
    top = 76                                    # room for the title and legend
    left = margin + box_w / 2
    width = max(2 * left + (leaves - 1) * sx, 2 * margin + legend_w, 260)
    height = top + depth * sy + r_in + 22 + margin   # +22 for input names

    def px(x):
        return left + x * sx

    def py(y):
        return top + y * sy

    def colour_of(sig):
        k = owner.get(sig)
        return UNCOVERED if k is None else COLOURS.get(cells[k][0], GREY)

    font = 'font-family="monospace"'
    parts = []

    # ---- title --------------------------------------------------------------
    title = f"Total area {area}"
    if delay is not None:
        title += f", delay {delay}"
    parts.append(f'<text x="{margin}" y="26" font-size="16" font-weight="bold" '
                 f'{font}>{escape(title)}</text>')

    # ---- legend: one swatch + name per cell type used ----------------------
    lx = margin
    for cell in used:
        parts.append(f'<rect x="{lx}" y="38" width="14" height="14" rx="3" '
                     f'fill="{COLOURS.get(cell, GREY)}"/>')
        parts.append(f'<text x="{lx + 18}" y="50" font-size="12" {font}>'
                     f'{escape(cell)}</text>')
        lx += 18 + len(cell) * 7 + 16

    # ---- lines first, so the boxes cover their ends -------------------------
    for sig, x, y, parent in pos:
        if parent is None:
            continue
        psig, pxx, pyy, _ = pos[parent]
        k = owner.get(sig)
        if k is not None and k == owner.get(psig):        # inside one cell
            style = f'stroke="{colour_of(sig)}" stroke-width="4"'
        else:                                               # between cells
            style = f'stroke="{GREY}" stroke-width="1.5"'
        parts.append(f'<line x1="{px(pxx):.1f}" y1="{py(pyy):.1f}" '
                     f'x2="{px(x):.1f}" y2="{py(y):.1f}" {style}/>')

    # ---- boxes and circles --------------------------------------------------
    for sig, x, y, parent in pos:
        cx, cy = px(x), py(y)
        if sig in nodes:
            fill = colour_of(sig)
            ink = "#111827" if fill == UNCOVERED else "#ffffff"
            parts.append(f'<rect x="{cx - box_w / 2:.1f}" y="{cy - box_h / 2:.1f}" '
                         f'width="{box_w:.1f}" height="{box_h}" rx="4" fill="{fill}"/>')
            parts.append(f'<text x="{cx:.1f}" y="{cy + 4:.1f}" font-size="11" '
                         f'text-anchor="middle" fill="{ink}" {font}>'
                         f'{escape(labels[sig])}</text>')
        else:
            parts.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r_in}" '
                         f'fill="#ffffff" stroke="{GREY}" stroke-width="1.5"/>')
            parts.append(f'<text x="{cx:.1f}" y="{cy + r_in + 14:.1f}" font-size="11" '
                         f'text-anchor="middle" {font}>{escape(sig)}</text>')

    # ---- cell name just above the box at each cell's root -------------------
    where = {sig: (x, y) for sig, x, y, _ in pos if sig in nodes}
    for cell, r in cells:
        if r not in where:
            continue
        x, y = where[r]
        parts.append(f'<text x="{px(x) + box_w / 2:.1f}" y="{py(y) - box_h / 2 - 4:.1f}" '
                     f'font-size="10" font-weight="bold" text-anchor="end" '
                     f'fill="{COLOURS.get(cell, GREY)}" stroke="#ffffff" stroke-width="3" '
                     f'paint-order="stroke" {font}>{escape(cell)}</text>')

    w, h = round(width), round(height)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}">'
            f'<rect width="{w}" height="{h}" fill="#ffffff"/>'
            + "".join(parts) + '</svg>')