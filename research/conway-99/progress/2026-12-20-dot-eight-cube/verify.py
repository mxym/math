"""All labelled ten-edge triples after normalizing each individual part."""

import os
from collections import Counter
from itertools import combinations, permutations, product
from pathlib import Path
from subprocess import check_output, run
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
CHECK = HERE.parent / "2026-12-20-eleven-edge-overlap" / "check.cpp"
P = list(permutations(range(4)))


def require(ok):
    if not ok:
        raise RuntimeError("unexpected census")


def add(g, edges):
    a = g[:]
    for i, j in edges:
        require(i != j and not a[i] >> j & 1)
        a[i] |= 1 << j
        a[j] |= 1 << i
    return a


def valid(g):
    return all(
        (x & g[j]).bit_count() + (x >> j & 1) <= 2
        for i, x in enumerate(g)
        for j in range(i)
    )


def parts():
    seen = set()
    freq = Counter()
    out = []
    for a in combinations(range(16), 10):
        if a in seen:
            continue
        edges = [(i // 4, 4 + i % 4) for i in a]
        g = add([0] * 8, edges)
        deg = list(map(int.bit_count, g))
        if min(deg) < 2 or not valid(g):
            continue
        seen.update(
            tuple(sorted(4 * f[i // 4] + h[i % 4] for i in a)) for f in P for h in P
        )
        num = sum(deg[i] == deg[j] == 2 for i, j in edges)
        freq[num] += 1
        if num <= 1:
            out.append((edges, [4 - d for d in deg]))
    require(freq == {0: 1, 1: 1, 2: 3, 3: 1})
    return out


def links(a, b, k):
    dx = a[1][4 * k : 4 * k + 4]
    dy = b[1][4 * k : 4 * k + 4]
    for rows in product(*(combinations(range(4), n) for n in dx)):
        if [sum(t in r for r in rows) for t in range(4)] == dy:
            yield [(4 * k + x, 4 * k + y + 8) for x, r in enumerate(rows) for y in r]


def setup(a, b):
    g = add([0] * 16, a[0] + [(8 + x, 8 + y) for x, y in b[0]])
    for e, f in product(links(a, b, 0), links(a, b, 1)):
        if valid(add(g, e + f)):
            yield e + f


def charts():
    local = parts()
    blocks = {
        (i, j): list(setup(local[i], local[j])) for i in range(2) for j in range(i, 2)
    }
    require(list(map(len, blocks.values())) == [18, 8, 64])
    for k in range(4):
        t = [0] * (3 - k) + [1] * k
        b = add(
            [0] * 24,
            [(8 * u + x, 8 * u + y) for u, i in enumerate(t) for x, y in local[i][0]],
        )
        pairs = [
            [[(x + 8 * i, y + 8 * (j - 1)) for x, y in e] for e in blocks[t[i], t[j]]]
            for i, j in combinations(range(3), 2)
        ]
        for r, s in product(*pairs[:2]):
            a = add(b, r + s)
            if not valid(a):
                continue
            for w in pairs[2]:
                c = add(a, w)
                if valid(c):
                    yield k, c


def main():
    cases = list(charts())
    require(Counter(k for k, _ in cases) == {1: 16, 3: 4096})
    text = "".join(" ".join(map(str, (i, *g))) + "\n" for i, (_, g) in enumerate(cases))
    with TemporaryDirectory() as d:
        exe = Path(d) / "check"
        run(
            [os.environ.get("CXX", "c++"), "-std=c++17", "-O3", CHECK, "-o", exe],
            check=True,
        )
        output = check_output([exe], input=text, text=True)
    rows = [tuple(map(int, t.split())) for t in output.splitlines()]
    require(len(rows) == len(cases))
    for i, row in enumerate(rows):
        require(len(row) == 7 and row[0] == i and row[3:] == (0, 0, 0, 0))
    hist = Counter(row[1] for row in rows)
    print("counts by mask catalogue", sorted(hist.items()))
    print(
        "charts, calls, completed multisets",
        len(rows),
        sum(r[2] for r in rows),
        sum(r[3] for r in rows),
    )


if __name__ == "__main__":
    main()
