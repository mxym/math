"""Exact finite Gram check at 030 and 032. Python 3.9+, no solver."""
from collections import Counter
from itertools import combinations, product
from math import comb, prod
if not __debug__:
    raise RuntimeError("the certificate uses assertions")


def rank(a):
    # Row elimination modulo 7, including degenerate leading submatrices.
    a = [list(row) for row in a]
    k = 0
    for j in range(len(a)):
        i = next((i for i in range(k, len(a)) if a[i][j] % 7), None)
        if i is None:
            continue
        a[i], a[k] = a[k], a[i]
        u = pow(a[k][j], -1, 7)
        for i in range(k + 1, len(a)):
            t = a[i][j] * u % 7
            if t:
                a[i] = [(v - t * w) % 7 for v, w in zip(a[i], a[k])]
        k += 1
    return k


def extend(k, n):
    """First k independent *vertices of the bad graph*, then their mates."""
    layers = [()]
    ans = []
    for i in range(n):
        nxt = []
        for old in layers:
            # Sort the k representatives with the paired ones first.
            # For their mates the entry 2 is the negative of 5 modulo 7.
            mag = [2 if i >= k and j == i - k else 1 for j in range(i)]
            for signs in product((1, -1), repeat=max(0, i - 1)):
                row = tuple(a * b for a, b in zip(mag, (1,) + signs))
                new = tuple(r + (b,) for r, b in zip(old, row)) + (row + (0,),)
                if rank(new) <= 5:
                    nxt.append(new)
        layers = nxt
        ans.append(len(nxt))
    return ans


def parts(n, lim=3):
    if n == 0:
        yield ()
    for size in range(1, min(n, lim) + 1):
        for p in parts(n - size, size):
            yield (size,) + p


def main():
    allowed = {0, 1, 2, 4}
    assert not {abs((21 - 10 + x) // 2) for x in (-5, -1, 1, 5)} & allowed
    assert {6 + x for x in (-2, 0, 2)} & allowed == {4}
    a, b = extend(6, 7), extend(5, 10)
    print('030, six representatives and one mate:', a)
    print('030, five representatives and five mates:', b)
    assert a == [1, 1, 2, 8, 64, 90, 0]
    assert b == [1, 1, 2, 8, 64, 170, 318, 248, 96, 0]
    for m in range(1, 10):
        for bad in range(max(0, m-5) if m > 6 else 0, m//2 + 1):
            good = comb(m, 2) - bad
            assert 2*bad <= m and good+bad <= 4*m
            assert 8*good <= 20*m + 19*bad
    det = lambda s: pow(12, s-1, 7)*(12 - 2*s) % 7
    assert [det(i) for i in (1, 2, 3)] == [3, 5, 3]
    sq = {i*i % 7 for i in range(1,7)}
    live = []
    for m in range(1,6):
        for p in parts(m):
            if m == 5:
                if prod(map(det, p)) % 7 not in sq:
                    continue
                live.append(p)
            bad = sum(comb(j,2) for j in p)
            good = comb(m,2) - bad
            assert bad <= m and good+bad <= 2*m
            assert 2*good <= 3*m + 3*bad
    print('032, necessary components at five:', live)
    assert set(live) == {(2,1,1,1),(3,2)}
    print('PASS: at most nine splits at 030 and five at 032; both ledgers')


if __name__ == "__main__":
    main()
