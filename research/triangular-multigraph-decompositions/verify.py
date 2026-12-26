"""Check the positive decompositions by comparing literal unordered edge sets.

Python 3.10+ and the standard library suffice. No search solver or group theory
package is used. The first four rows use 21 vertices, and the last uses 28.
"""
from itertools import combinations
from collections import Counter

# (v, multiplicity, (a,b) or (a,b,d) for each invariant copy, seed block 0,
#  full seed block 3 if present, counts on the reduced list of pairs).
DATA = [
    (7, 4, "66", "13 35 34 02 23 06 24", "",
     "1001100011", "3443344433"),
    (7, 5, "66 61 56", "45 03 12 34 23 35 04", "",
     "2013212112", "3542343443"),
    (7, 6, "66 61 60 54 43", "02 34 35 26 03 12 23", "",
     "3113433124", "3553233542"),
    (7, 7, "66 62 60 56 51 50 40", "45 56 14 05 02 15 25", "",
     "3136534433", "4641243344"),
    (8, 4, "101 313", "04 46 27 26 05 25 67", "07 12 24 56 14 36 35",
     "110211011211010102", "334233433233434342"),
]


def edge(a, b):
    return frozenset((a, b))


def invariant(v, params):
    a, b, *d = map(int, params)
    labels = {}
    for h in range(3):
        for i in range(7):
            r = (a*i + b*2**h) % 7
            labels[h, i] = edge(r, (r + 2**h) % 7)
    if v == 8:
        for i in range(7):
            labels[3, i] = edge(d[0]*i % 7, 7)
    return labels


def seed(row, last):
    labels = {}
    for i, pair in enumerate(row.split()):
        for h in range(3):
            labels[h, i*2**h % 7] = frozenset(
                t*2**h % 7 if t != 7 else 7 for t in map(int, pair)
            )
    for i, pair in enumerate(last.split()):
        labels[3, i] = frozenset(map(int, pair))
    return labels


def verify(v, m, params, row, last, left, right):
    vertices = [(h, i) for h in range(v-4) for i in range(7)]
    labels = {edge(i, j) for i, j in combinations(range(v), 2)}
    fixed = [invariant(v, s) for s in params.split()]
    start = seed(row, last)
    shifted = [{(h, i): start[h, (i+t) % 7] for h, i in vertices}
               for t in range(7)]
    copies = fixed + shifted
    if len(copies) != m*(v+1)//4 or m*(v+1) % 4:
        raise ValueError("copy count")
    graphs = []
    for label in copies:
        if set(label) != set(vertices) or set(label.values()) != labels:
            raise ValueError("the labels are not a bijection")
        graphs.append(frozenset((x, y) for x, y in combinations(vertices, 2)
                                if label[x] & label[y]))
    # The direct check does not depend on the orbit reduction in the note.
    if len(set(graphs)) != len(graphs):
        raise ValueError("a repeated copy in a displayed certificate")
    counts = Counter(pair for graph in graphs for pair in graph)
    for pair in combinations(vertices, 2):
        if counts[pair] != m:
            raise ValueError((v, m, pair, counts[pair]))
    reps = [((0, 0), (0, i)) for i in (1, 2, 3)]
    reps += [((0, 0), (1, i)) for i in range(7)]
    if v == 8:
        reps += [((0, 0), (3, i)) for i in range(7)] + [((3, 0), (3, 1))]
    for block, word in [(graphs[:-7], left), (graphs[-7:], right)]:
        got = "".join(str(sum(pair in g for g in block)) for pair in reps)
        if got != word:
            raise ValueError((v, m, got, word))
    print(f"T({v}), m={m}: {len(graphs)} distinct copies, "
          f"{len(vertices)} vertices, all {len(counts)} pairs verified")


if __name__ == "__main__":
    for entry in DATA:
        verify(*entry)
