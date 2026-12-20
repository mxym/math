"""Enumerate the incidence and matching data of an extremal zero-star set."""

from functools import lru_cache
from itertools import combinations, permutations

V = range(9)
W = range(18)
PAIRS = tuple(combinations(V, 2))
EXPECTED = {
    3: (12, 1, 6366072, 76392864, 60224),
    6: (432, 12, 526522, 18982056, 264936),
    9: (1480, 86, 130994, 2165812, 120342),
}


def bits(x):
    while x:
        low = x & -x
        x -= low
        yield low.bit_length() - 1


def cycles(length):
    adj = [0] * 9
    for start in [0, *range(length, 9, 3)]:
        n = 3 if start else length
        for j in range(n):
            adj[start + j] = sum(1 << (start + (j + d) % n) for d in (-1, 1))
    return adj


def move(word, perm):
    return sum(1 << perm[x] for x in bits(word))


def group(adj):
    return [p for p in permutations(V) if all(move(adj[i], p) == adj[p[i]] for i in V)]


def designs(adj):
    need = [2 - ((adj[i] >> j) & 1) - (adj[i] & adj[j]).bit_count() for i, j in PAIRS]
    closed = {m | (1 << i) for i, m in enumerate(adj)}
    choices = [[] for _ in PAIRS]
    triples = {}
    for sites in combinations(V, 3):
        mask = sum(1 << x for x in sites)
        if mask in closed:
            continue
        terms = [PAIRS.index(pair) for pair in combinations(sites, 2)]
        triples[mask] = terms
        for j in terms:
            choices[j].append(mask)

    def generate(prefix):
        best, count, margin = None, None, 100
        for j, n in enumerate(need):
            if not n:
                continue
            options = [s for s in choices[j] if all(need[i] for i in triples[s])]
            if len(options) < n:
                return
            if len(options) - n < margin:
                best, count, margin = options, n, len(options) - n
                if not margin:
                    break
        if best is None:
            if len(prefix) != 18 or len(set(prefix)) != 18:
                raise ValueError(prefix)
            yield tuple(sorted(prefix))
            return
        for block in combinations(best, count):
            for s in block:
                for i in triples[s]:
                    need[i] -= 1
            if min(need) >= 0:
                yield from generate(prefix + block)
            for s in block:
                for i in triples[s]:
                    need[i] += 1

    return generate(())


def allowable(adj, words):
    blocked = [
        sum(1 << i for i in V if (s & (adj[i] | (1 << i))).bit_count() == 2)
        for s in words
    ]
    return [
        sum(
            1 << j
            for j, t in enumerate(words)
            if (s & t).bit_count() <= 1 and not s & blocked[j] and not t & blocked[i]
        )
        for i, s in enumerate(words)
    ]


def first(allowed, remaining):
    return min(bits(remaining), key=lambda i: (allowed[i] & remaining).bit_count())


def count_invariant(allowed, p):
    @lru_cache(None)
    def visit(remaining):
        if not remaining:
            return 1
        i = first(allowed, remaining)
        total = 0
        for j in bits(remaining & allowed[i]):
            a, b, rest = i, j, remaining
            while True:
                edge = (1 << a) | (1 << b)
                if edge & rest != edge:
                    if {a, b} == {i, j}:
                        total += visit(rest)
                    break
                rest ^= edge
                a, b = p[a], p[b]
        return total

    result = visit((1 << 18) - 1)
    visit.cache_clear()
    return result


def check(length):
    adj = cycles(length)
    sym = group(adj)
    found = set()
    raw = full = orbits = representatives = 0
    count = 0
    for words in designs(adj):
        count += 1
        if words in found:
            continue
        representatives += 1
        stabilizer = []
        for p in sym:
            images = [move(w, p) for w in words]
            ordered = tuple(sorted(images))
            found.add(ordered)
            if ordered == words:
                stabilizer.append(tuple(words.index(w) for w in images))
        allowed = allowable(adj, words)
        fixed = {p: count_invariant(allowed, p) for p in stabilizer}
        identity = fixed[tuple(W)]
        raw += identity
        full += identity * (len(sym) // len(fixed))
        if sum(fixed.values()) % len(fixed):
            raise ValueError("Nonintegral orbit count")
        orbits += sum(fixed.values()) // len(fixed)
        if length == 9:
            verify_rank(adj, words, allowed, identity)
    row = count, representatives, raw, full, orbits
    if len(found) != count or row != EXPECTED[length]:
        raise ValueError(row)
    print(length, *row, flush=True)


def verify_rank(adj, words, allowed, expected):
    """For a nine-cycle check the small Schur complement by exact elimination."""
    neighbors = [[int((adj[i] >> j) & 1) for j in V] for i in V]
    entries = [tuple(bits(w)) for w in words]
    base = [
        [
            24 * (i == j)
            - 8 * neighbors[i][j]
            - 3 * sum(i in s and j in s for s in entries)
            + 8
            for j in V
        ]
        for i in V
    ]

    def positive():
        a = [row.copy() for row in base]
        previous = 1
        for i in V:
            pivot = a[i][i]
            if pivot <= 0:
                raise ValueError("Failed positivity check")
            for j in range(i + 1, 9):
                for k in range(j, 9):
                    value = a[j][k] * pivot - a[i][j] * a[i][k]
                    a[j][k], remainder = divmod(value, previous)
                    if remainder:
                        raise ArithmeticError("Nonintegral Schur update")
            previous = pivot

    def adjust(u, v, d):
        for i in entries[u]:
            for j in entries[v]:
                base[i][j] += d
                base[j][i] += d

    def visit(remaining):
        if not remaining:
            positive()
            return 1
        i = first(allowed, remaining)
        total = 0
        for j in bits(remaining & allowed[i]):
            adjust(i, j, -1)
            total += visit(remaining ^ (1 << i) ^ (1 << j))
            adjust(i, j, 1)
        return total

    if visit((1 << 18) - 1) != expected:
        raise ValueError("Mismatched matching counts")


if __name__ == "__main__":
    print("largest-cycle incidences orbits fixed-incidence all-matchings pair-orbits")
    for length in (3, 6, 9):
        check(length)
