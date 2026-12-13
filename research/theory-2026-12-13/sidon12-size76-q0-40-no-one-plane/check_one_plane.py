"""Graphs for one mixed plane in the 24-point anti-radical cut."""
from collections import Counter

N = 12
ALL = (1 << N) - 1
DEG = (1, 1) + (3,) * 10

def charts():
    rows = [0] * N

    def visit(i, classes):
        if i == N:
            yield tuple(rows)
            return
        first = classes[0]
        assert first[0] == i
        rest = ([first[1:]] if len(first) > 1 else []) + classes[1:]
        need = DEG[i] - rows[i].bit_count()
        if not 0 <= need <= N - i - 1:
            return

        def split(j, k, next_classes):
            if j == len(rest):
                if k == 0:
                    yield from visit(i + 1, next_classes)
                return
            cell = rest[j]
            target = DEG[cell[0]] - rows[cell[0]].bit_count()
            assert all(DEG[x] - rows[x].bit_count() == target for x in cell)
            limit = len(cell) if target > 0 else 0
            for n in range(min(limit, k) + 1):
                inside, outside = cell[:n], cell[n:]
                for x in inside:
                    rows[i] ^= 1 << x
                    rows[x] ^= 1 << i
                parts = [p for p in (inside, outside) if p]
                yield from split(j + 1, k - n, next_classes + parts)
                for x in inside:
                    rows[i] ^= 1 << x
                    rows[x] ^= 1 << i

        yield from split(0, need, [])

    yield from visit(0, [list(range(2)), list(range(2, N))])

def radical(adj):
    # All even words via the basis e_i+e_11; act by I+adj.
    rows = [r ^ (1 << i) for i, r in enumerate(adj)]
    images = [0] * 2048
    for x in range(1, 2048):
        i = (x & -x).bit_length() - 1
        images[x] = images[x ^ (1 << i)] ^ rows[i] ^ rows[11]
    return [x | ((x.bit_count() % 2) << 11) for x, y in enumerate(images)
            if y == 0 or y == ALL]

def Q(adj, x):
    twice = sum((r & x).bit_count() for i, r in enumerate(adj) if x >> i & 1)
    assert not (twice % 2 or x.bit_count() % 2)
    return (x.bit_count() // 2 + twice // 2) % 2

counts = [0] * 4
violations = Counter()
for graph in charts():
    assert tuple(x.bit_count() for x in graph) == DEG
    assert all(not (r >> i & 1) for i, r in enumerate(graph))
    assert all((graph[i] >> j & 1) == (graph[j] >> i & 1)
               for i in range(N) for j in range(i))
    counts[0] += 1
    K = radical(graph)
    if len(K) != 8:
        continue
    counts[1] += 1
    assert 0 in K and ALL in K
    if any(c.bit_count() not in (0, 6, 12) for c in K):
        continue
    counts[2] += 1
    bad = [c for c in K if Q(graph, c)]
    violations[len(bad)] += 1
    print("graph", *graph, "kernel", *K, "Q-nonzero", *bad)
    if not bad:
        counts[3] += 1
print("generated rank-eight weights Q-zero", *counts)
print("Q violations", sorted(violations.items()))
assert counts == [576, 393, 13, 0]
