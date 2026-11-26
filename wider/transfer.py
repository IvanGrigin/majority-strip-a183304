"""Count locally stable binary strips; bit j is cell j of a row."""
from collections import Counter
from functools import cache


def build(width):
    if width < 1:
        raise ValueError("width must be positive")
    rows = range(1 << width)

    @cache
    def frontier(above, row):
        required = 0
        may_stop = True
        for j in range(width):
            cell = (row >> j) & 1
            colors = [(row >> k) & 1 for k in (j-1, j+1) if 0 <= k < width]
            if above is not None:
                colors.append((above >> j) & 1)
            excess = 2*colors.count(cell) - len(colors)
            if excess > 1:
                return None
            if excess > 0:
                may_stop = False
            if excess >= 0:
                required |= 1 << j
        return row, required, may_stop

    initial = Counter(frontier(None, row) for row in rows if row % 2 == 0)
    initial.pop(None, None)
    states = list(initial)
    indices = {s: i for i,s in enumerate(states)}
    edges = []
    for row, required, may_stop in states:
        targets = []
        for candidate in rows:
            if (row ^ candidate) & required != required:
                continue
            state = frontier(row, candidate)
            if state is None:
                continue
            if state not in indices:
                indices[state] = len(states)
                states.append(state)
            targets.append(indices[state])
        edges.append(targets)

    # Refine by stop status and successor multiplicities until stable.
    groups = [int(s[2]) for s in states]
    while True:
        labels = {}
        refined = []
        for i,targets in enumerate(edges):
            signature = groups[i], tuple(sorted(Counter(groups[j] for j in targets).items()))
            refined.append(labels.setdefault(signature, len(labels)))
        if len(labels) == len(set(groups)):
            groups = refined
            break
        groups = refined
    first = [groups.index(i) for i in range(len(labels))]
    quotient = [Counter(groups[j] for j in edges[i]) for i in first]
    start = Counter(groups[indices[s]] for s in initial.elements())
    stop = [int(states[i][2]) for i in first]
    return quotient, start, stop


def counts(system, limit):
    edges, start, suffix = system
    out = [0]
    for n in range(1,limit+1):
        out.append(sum(v*suffix[j] for j,v in start.items()))
        suffix = [sum(m*suffix[j] for j,m in targets.items()) for targets in edges]
    return out
