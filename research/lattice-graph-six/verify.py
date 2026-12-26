"""Check the seven grids in proof.md. Run with python3 -I -B verify.py."""

from collections import Counter
from itertools import combinations, product

D = (
    (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0),
    (0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5),
    (0, 0, 2, 3, 1, 5, 4, 5, 1, 2, 3, 4),
    (0, 1, 0, 5, 3, 4, 1, 5, 4, 3, 2, 2),
    (0, 3, 0, 2, 5, 1, 5, 4, 2, 4, 3, 1),
    (0, 4, 2, 0, 4, 3, 5, 1, 3, 1, 2, 5),
)
PAIRS = ((0, 4), (1, 2), (3, 9), (5, 6), (7, 10), (None, 8), (None, 11))
POINTS = tuple(product(range(6), repeat=2))
EDGES = tuple(combinations(POINTS, 2))


def check(condition, message):
    if not condition:
        raise ValueError(message)


def value(point, column):
    a, t = point
    return a if column is None else (t + D[a][column]) % 6


def main():
    graphs = []
    for i, j in PAIRS:
        cells = {p: (value(p, i), value(p, j)) for p in POINTS}
        check(set(cells.values()) == set(POINTS), f"Grid {(i, j)} misses a cell")
        graph = frozenset(
            (p, q) for p, q in EDGES
            if cells[p][0] == cells[q][0] or cells[p][1] == cells[q][1]
        )
        check(len(graph) == 180, f"Wrong edge count for {(i, j)}")
        graphs.append(graph)

    check(len(set(graphs)) == 7, "Expected seven distinct labeled graphs")
    counts = Counter(sum(e in g for g in graphs) for e in EDGES)
    complement = Counter(sum(e not in g for g in graphs) for e in EDGES)
    check(counts == {2: 630}, f"Grid multiplicities {counts}")
    check(complement == {5: 630}, f"Complement multiplicities {complement}")
    print("Verified 7 distinct grids with 36 cells and 180 edges each.")
    print("All 630 pairs have multiplicity 2 in the grids and 5 in their complements.")


if __name__ == "__main__":
    main()
