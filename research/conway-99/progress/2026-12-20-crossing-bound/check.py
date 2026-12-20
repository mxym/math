"""Check the new identity calculation and finite arithmetic, with Python 3.10+."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("Run without -O.")

# Reuse the repository's injective-map elimination, not Buchanan's verifier.
flags = run_path(str(Path(__file__).resolve().parents[3] /
                     "conway-99-involution/order-nine-flags/check.py"))

# Earlier-neighbour rows and unlabelled weights from Andrew Buchanan, note 7,
# appendix, 2026-12-17, commit abd188d6b1c6cdbf8f39d9c7a72859ca66d761f6.
terms = [
    (2240, [0, 0, 0, 0, 0, 0, 15, 51, 60]),
    (480,  [0, 0, 0, 0, 2, 6, 26, 29, 108]),
    (1120, [0, 0, 0, 0, 2, 7, 13, 60, 90]),
    (800,  [0, 0, 0, 0, 2, 7, 26, 29, 108]),
    (640,  [0, 0, 0, 0, 3, 7, 25, 30, 108]),
    (2240, [0, 0, 0, 1, 2, 4, 15, 51, 60]),
    (640,  [0, 0, 0, 1, 2, 7, 25, 30, 116]),
    (5760, [0, 0, 0, 1, 6, 7, 26, 29, 108]),
    (4480, [0, 0, 2, 1, 2, 12, 25, 58, 116]),
]
prism = [0, 1, 3, 1, 10, 28]
grid = prism + [9, 82, 228]
diagonal = [0, 1, 3, 1, 9, 10, 52]


def key(rows):
    assert all(0 <= b < (1 << j) for j, b in enumerate(rows))
    return len(rows), sum(b << (j*(j-1)//2) for j, b in enumerate(rows))


def edges(rows):
    return {frozenset(pair) for pair in flags["edges"](flags["decode"](*key(rows)))}


def check_templates():
    def rook(n):
        return {frozenset((i, j)) for i, j in combinations(range(n), 2)
                if i // 3 == j // 3 or i % 3 == j % 3}
    assert edges(prism) == rook(6) and edges(grid) == rook(9)
    assert edges(diagonal) == {frozenset(p) for p in (
        (0, 1), (0, 2), (1, 2), (0, 3), (0, 4), (3, 4),
        (1, 5), (3, 5), (2, 6), (4, 6), (5, 6))}
    assert edges(terms[0][1]) == {
        frozenset((c, i)) for i in range(6) for c in range(6, 9)
        if c != 8 - i // 2}
    # The last term has two triangular bases and three capped rungs.
    p = [3, 5, 7, 6, 8, 4, 0, 2, 1]
    assert edges(terms[-1][1]) == {frozenset(p[i] for i in pair)
                                   for pair in rook(9) if not (6 in pair and min(pair) == 6)}


def aut(rows):
    g = flags["decode"](*key(rows))
    p = []

    def visit():
        i = len(p)
        if i == len(g):
            return 1
        count = 0
        for u, nb in enumerate(g):
            if u in p or nb.bit_count() != g[i].bit_count():
                continue
            if all((nb >> v & 1) == (g[i] >> j & 1) for j, v in enumerate(p)):
                p.append(u)
                count += visit()
                p.pop()
        return count
    return visit()


def identity():
    check_templates()
    result = Counter()
    orders = []
    for weight, rows in terms + [(40320, prism), (53760, grid), (6720, diagonal)]:
        coeff, _ = flags["induced"](*key(rows))
        orders.append(aut(rows))
        flags["plus"](result, coeff, Fraction(weight, orders[-1]))
    assert orders == [48, 2, 1, 1, 2, 6, 2, 4, 4, 12, 72, 4]
    assert dict(result) == {(0, 0): 37255680}
    print("Automorphism orders H1..H9, P, g, D:", *orders)
    print("Remaining terms after elimination:", dict(result))


def endpoints():
    # Solve 6P + 8g + D + H/3 + 4V/3 <= 5544 and
    # 3H >= 99 - 2*(n + 9g - 2079) - 4V, dropping D.
    feasible = {}
    for n in range(0, 1609, 3):
        p = (4158 - n) // 3
        for g in range(2079 // 9 + 1):
            delta = n + 9*g - 2079
            limit = 9*(5544 - 6*p - 8*g) - 99 + 2*delta
            assert limit == 20*n - 29205 - 54*g
            if delta >= 0 and limit >= 0:
                feasible[n, g] = limit // 8
    assert feasible == {(1605, 53): 4, (1608, 53): 11, (1608, 54): 4}
    print("Upper bounds on V before switching:", feasible)
    for v in range(2, 5):
        u = v + 3
        q, rem = divmod(4*v, u)
        lower = u*q*(q-1)//2 + rem*q
        upper = v*(v-1)//2 + v//2
        assert lower > upper
        print("Switch pairs for V =", v, "require", lower, "<=", upper)
    # V=0 and V=1 at (1605,53) are disposed of by parity in the text.
    assert 209286 + 1608 == 210894


if __name__ == "__main__":
    identity()
    endpoints()
