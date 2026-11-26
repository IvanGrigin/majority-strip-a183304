"""Exact row-transfer proof for OEIS A183304. Python 3, standard library."""
from itertools import product

ROWS = tuple(product(range(2), repeat=3))
PAIRS = tuple(product(ROWS, repeat=2))


def valid(above, row, below):
    """Check each bit of row, using only the neighbors present on the board."""
    for j, bit in enumerate(row):
        neighbors = list(row[max(0,j-1):j]) + list(row[j+1:j+2])
        neighbors.extend(r[j] for r in (above, below) if r is not None)
        if 2 * neighbors.count(bit) > len(neighbors):
            return False
    return True


edges = {s: [(s[1], c) for c in ROWS if valid(*s, c)] for s in PAIRS}
start = {s for s in PAIRS if valid(None, *s)}
end = {s for s in PAIRS if valid(*s, None)}


def closure(seed, edges):
    seen = set(seed)
    todo = list(seed)
    while todo:
        for target in edges[todo.pop()]:
            if target not in seen:
                seen.add(target)
                todo.append(target)
    return seen


reverse = {s: [p for p in PAIRS if s in edges[p]] for s in PAIRS}
live = closure(start, edges) & closure(end, reverse)
# Group live pairs with identical counts of suffixes of each length.
classes = [live & end, live - end]
while True:
    refined = []
    for group in classes:
        buckets = {}
        for s in sorted(group):
            signature = tuple(sum(t in g for t in edges[s]) for g in classes)
            buckets.setdefault(signature, set()).add(s)
        refined.extend(buckets.values())
    if len(refined) == len(classes):
        break
    classes = refined

for group in classes:
    s = min(group)
    print('class', ' '.join(''.join(map(str,a+b)) for a,b in sorted(group)),
          'start',len(start & group),'end',int(s in end),
          'transitions',[sum(t in g for t in edges[s]) for g in classes])

# A separate certificate on all 64 raw pairs. The vector entries count ways to
# complete a board with zero, one, ... further transfers, given its final pair.
v = {s: int(s in end) for s in PAIRS}
vectors = [v]
for _ in range(66):
    v = {s: sum(v[t] for t in edges[s]) for s in PAIRS}
    vectors.append(v)
terms = [sum(valid(None,r,None) for r in ROWS)] + [
    sum(v[s] for s in start) for v in vectors]
assert terms[:4] == [2,8,18,38]
assert all(terms[i] == 2*terms[i-1]+terms[i-3] for i in range(3,len(terms)))
print('Full transfer certificate passed for n=4 and all 64 initial residuals.')
