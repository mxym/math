"""Exact terminal tests for two Fano stars, using the Python standard library."""
from collections import Counter
from itertools import combinations, product
from math import isqrt
from pathlib import Path


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def positions(mask):
    return [i for i in range(mask.bit_length()) if mask >> i & 1]


def graph(mask, rows):
    a = [0] * 47

    def edge(i, j):
        a[i] |= 1 << j
        a[j] |= 1 << i

    for p, n in product(range(1, 8), repeat=2):
        if (p & n).bit_count() % 2:
            edge(p - 1, 6 + n)
    labels = [2, 2, 4, 4, 6, 6, 1, 3, 5, 7]
    mates = {(0, 5), (1, 2), (3, 4)}
    for i, n in enumerate(labels):
        edge(0, 29 + i)
        edge(n + 6, 29 + i)
    for i, j in mates:
        edge(29 + i, 29 + j)
    pairs = [(i, j) for i, j in combinations(range(10), 2)
             if labels[i] != labels[j] and (i, j) not in mates]
    require(0 < mask < 1 << 39 and mask.bit_count() == 15, "bad diagram")
    for z, tag in enumerate(positions(mask), 14):
        i, j = pairs[tag]
        edge(z, 29 + i)
        edge(z, 29 + j)
    require(all(sum(a[i] >> j & 1 for j in range(14, 29)) == 3
                for i in range(29, 39)), "not cubic")
    require(len(rows) == 8, "incomplete second star")
    for i, m in enumerate(rows, 39):
        require(0 < m < 1 << 39 and m.bit_count() == 7 and m >> 8 & 1, "bad row")
        for j in positions(m):
            edge(i, j)
    edge(41, 42)
    return a


def divide(a, b):
    q, r = divmod(a, b)
    require(not r, "nonintegral determinant step")
    return q


def eliminate(a):
    # Fraction-free Gauss-Jordan on [D | I] with D=27I-9A+J.
    n = len(a)
    w = [[1 + 27 * (i == j) - 9 * (a[i] >> j & 1) for j in range(n)]
         + [int(i == j) for j in range(n)] for i in range(n)]
    pivots, d = [], 1
    for k in range(n):
        t = w[k][k]
        if not t:
            if any(w[j][k] for j in range(n) if j not in pivots):
                return None
            continue
        if t < 0:
            return None
        pivots.append(k)
        if len(pivots) > 44:
            return None
        for i in range(n):
            if i != k:
                h = w[i][k]
                w[i] = [divide(x * t - h * y, d) for x, y in zip(w[i], w[k])]
        d = t
    return pivots, d, w


def extend(a, piv, d, w, q=2, n=1):
    # q and n are labels, not vertex positions. Here the two necessary
    # star contacts may coincide at position 29 or 30.
    require((q, n) == (2, 1), "unsupported extra fiber")
    outside = sorted(set(range(47)) - set(piv))
    null = []
    for j in outside:
        f = [0] * 47
        f[j] = d
        for i in piv:
            f[i] = -w[i][j]
        null.append((f, sum(f)))
    adj = [[w[i][j + 47] if i in piv and j in piv else 0 for j in range(47)]
           for i in range(47)]
    sums = [sum(x) for x in adj]
    constant = 28*d - sum(sums)
    forbidden = [0] * 47
    for i, j in combinations(range(47), 2):
        if (a[i] & a[j]).bit_count() + (a[i] >> j & 1) >= 2:
            forbidden[i] |= 1 << j
            forbidden[j] |= 1 << i
    count = [0] * 5
    options = [(29,), (30,)] + list(product(range(31, 39), range(39, 47)))
    for star, triple in product(options, combinations(range(14, 29), 3)):
        count[0] += 1
        support = (q - 1, 6 + n, *star, *triple)
        mask = sum(1 << j for j in support)
        if any(forbidden[j] & mask for j in support):
            continue
        if any((mask & a[j]).bit_count() + (mask >> j & 1) > 2 for j in range(47)):
            continue
        count[1] += 1
        if any(total != 9 * sum(f[j] for j in support) for f, total in null):
            continue
        count[2] += 1
        # det D on the pivot set with the proposed site appended.
        v = constant + 18 * sum(sums[j] for j in support)
        v -= 81 * sum(adj[i][j] for i in support for j in support)
        if v < 0:
            continue
        count[3] += 1
        if len(piv) == 44:
            if v:
                continue
        elif len(piv) == 43:
            if isqrt(v)**2 != v:
                continue
        count[4] += 1
    require(count[0] == 30030, "missing star choices")
    return tuple(count)


def terminal(mask, rows, use_columns=False):
    a = graph(mask, rows)
    if use_columns:
        from columns import shortage
        out = shortage(a)
        if out is not None:
            return out
    if any((a[i] & a[j]).bit_count() + (a[i] >> j & 1) > 2
           for i, j in combinations(range(47), 2)):
        return ("pairs",)
    result = eliminate(a)
    if result is None:
        return ("psd-or-rank",)
    piv, d, w = result
    rank = len(piv)
    scaled = divide(d, 9**(rank - 1))
    if rank == 44 and isqrt(scaled)**2 != scaled:
        return ("nonsquare", scaled)
    count = extend(a, piv, d, w)
    require(not count[-1], ("unresolved terminal", mask, rows, rank, scaled, count))
    return ("fiber", rank, scaled, *count)


def check_file(path):
    totals = Counter()
    seen = set()
    for line in path.read_text("ascii").splitlines():
        if not line or line.startswith("#"):
            continue
        fields = line.split()
        index, mask, mode, multiplicity, *rows = map(int, fields[:12])
        key = (index, mode, *rows)
        require(key not in seen and multiplicity > 0, "duplicate or empty leaf")
        seen.add(key)
        out = terminal(mask, rows, fields[12] in ("span", "rank7"))
        require(tuple(map(str, out)) == tuple(fields[12:]), ("terminal mismatch", key, out))
        totals[out[0]] += 1
        totals["lifts"] += multiplicity
    print(path.name, "terminal records", len(seen), dict(totals))


if __name__ == "__main__":
    import sys
    paths = [Path(s) for s in sys.argv[1:]] or sorted(Path(__file__).parent.glob("leaves-m*.txt"))
    require(paths, "no leaf files")
    for file in paths:
        check_file(file)
