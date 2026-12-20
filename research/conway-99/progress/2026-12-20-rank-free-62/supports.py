"""Enumerate the 6+2 signed charts and literal relabellings."""

from itertools import combinations, permutations, product
from collections import Counter

V = range(8)
W = (85, 90, 102, 105, 141, 147, 170, 180)


def bits(w):
    return [j for j in range(w.bit_length()) if w >> j & 1]


def dual(w):
    return tuple(sum(1 << i for i, t in enumerate(w) if t >> j & 1) for j in V)


def act(w, g):
    return sum(1 << g[j] for j in bits(w))


def autos():
    for p in permutations(V):
        u = [act(w, p) for w in W]
        if set(u) == set(W):
            yield p + tuple(8 + W.index(w) for w in u)
        if set(u) == set(dual(W)):
            yield tuple(8 + i for i in p) + tuple(dual(W).index(w) for w in u)


def deficiency(T):
    return [
        (1 << i) | (1 << j)
        for i, j in combinations(V, 2)
        for _ in range(2 - (T[i] & T[j]).bit_count())
    ]


def supports():
    g = list(autos())
    assert len(g) == 12
    a, b = deficiency(dual(W)), deficiency(W)
    assert (
        sorted(Counter(a).values())
        == sorted(Counter(b).values())
        == [1, 1, 1, 1, 1, 1, 2]
    )
    choices = set(
        (i, j)
        for i in a
        for j in b
        if all((W[k] & i).bit_count() <= 1 for k in bits(j))
        and all((dual(W)[k] & j).bit_count() <= 1 for k in bits(i))
    )
    seen = set()
    for z in sorted(set(permutations(b))):
        if any(t not in choices for t in zip(a, z)):
            continue
        h = tuple(sorted(x + (y << 8) for x, y in zip(a, z)))
        if h in seen:
            continue
        if any((i & j).bit_count() > 2 for i, j in combinations(h, 2)):
            continue
        if any(
            sum((w >> i & 1) * (w >> (j + 8) & 1) for w in h) > 2 - (W[j] >> i & 1)
            for i, j in product(V, repeat=2)
        ):
            continue
        seen.update(tuple(sorted(act(w, p) for w in h)) for p in g)
        order = []

        def wt(i, j):
            return (h[i] & h[j]).bit_count() ** 2 if i != j else 0

        while len(order) < 8:
            order.append(
                max(
                    (i for i in V if i not in order),
                    key=lambda i: (
                        32 * sum(wt(i, j) for j in order) + sum(wt(i, j) for j in V)
                    ),
                )
            )
        v = tuple(h[j] for j in order)
        keep = {
            tuple(v.index(act(w, p)) for w in v)
            for p in g
            if set(act(w, p) for w in v) == set(v)
        }
        yield v, sorted(keep)


if __name__ == "__main__":
    families = sorted(supports())
    for j, (v, grp) in enumerate(families):
        print(j, len(grp), *W, *v, *(i for p in grp for i in p))
