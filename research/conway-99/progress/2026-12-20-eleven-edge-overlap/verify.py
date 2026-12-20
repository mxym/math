"""Generate the three eight-site parts and test the exterior equations."""

import os
from itertools import combinations, permutations, product
from pathlib import Path
from subprocess import check_output, run
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
Q = [
    (0, 5),
    (0, 6),
    (1, 4),
    (1, 5),
    (1, 7),
    (2, 4),
    (2, 6),
    (2, 7),
    (3, 5),
    (3, 6),
    (3, 7),
]
PAIRS = tuple(combinations(range(3), 2))


def check(ok):
    if not ok:
        raise ValueError("unexpected overlap census")


def add(g, edges):
    a = g[:]
    for i, j in edges:
        check(i != j and not a[i] >> j & 1)
        a[i] |= 1 << j
        a[j] |= 1 << i
    return a


def valid(g):
    return all(
        (x & g[j]).bit_count() + (x >> j & 1) <= 2
        for i, x in enumerate(g)
        for j in range(i)
    )


def links():
    degrees = [2, 1, 1, 1]
    for rows in product(*(combinations(range(4), n) for n in degrees)):
        if [sum(i in r for r in rows) for i in range(4)] == degrees:
            yield [(i, j) for i, r in enumerate(rows) for j in r]


def setup():
    b = add([0] * 16, Q + [(i + 8, j + 8) for i, j in Q])
    for e, f in product(links(), repeat=2):
        pairs = [(i, 8 + j) for i, j in e] + [(4 + i, 12 + j) for i, j in f]
        if valid(add(b, pairs)):
            yield pairs


def orbit(a):
    # Permute parts, optionally reverse all three signs, and independently
    # swap the two equivalent positions on both shores of each part.
    for blocks in permutations(range(3)):
        for swap, q, r, s in product(range(2), repeat=4):
            p = [
                8 * b
                + 4 * ((i // 4) ^ swap)
                + (3 - i % 4 if t and i % 4 in (1, 2) else i % 4)
                for b, t in zip(blocks, [q, r, s], strict=True)
                for i in range(8)
            ]
            yield tuple(
                sum(1 << j for j, x in enumerate(p) if a[i] >> x & 1) for i in p
            )


def charts():
    base = add([0] * 24, [(i + 8 * k, j + 8 * k) for k in range(3) for i, j in Q])
    blocks = list(setup())
    check(len(list(links())) == 27 and len(blocks) == 28)
    seen = set()
    graphs = []

    def extend(g, k):
        if k == 3:
            yield tuple(g)
            return
        s, t = PAIRS[k]
        for e in blocks:
            a = add(g, [(i + 8 * s, j + 8 * (t - 1)) for i, j in e])
            if valid(a):
                yield from extend(a, k + 1)

    all_graphs = list(extend(base, 0))
    for a in all_graphs:
        if a not in seen:
            seen.update(orbit(a))
            graphs.append(a)
    check(len(all_graphs) == 640 and set(all_graphs) == seen and len(graphs) == 18)
    return graphs


def main():
    graphs = charts()
    text = "".join(" ".join(map(str, (i, *a))) + "\n" for i, a in enumerate(graphs))
    with TemporaryDirectory() as d:
        exe = Path(d) / "check"
        run(
            [
                os.environ.get("CXX", "c++"),
                "-O3",
                "-std=c++17",
                HERE / "check.cpp",
                "-o",
                exe,
            ],
            check=True,
        )
        out = check_output([exe], input=text, text=True)
    check(out == (HERE / "counts.txt").read_text())
    data = [tuple(map(int, s.split())) for s in out.splitlines()]
    check([r[0] for r in data] == list(range(18)))
    check(all(r[3] == r[4] + r[5] and not r[6] for r in data))
    print(
        "Templates, covers, first failures, further failures",
        len(data),
        *(sum(r[i] for r in data) for i in (3, 4, 5)),
    )


if __name__ == "__main__":
    main()
