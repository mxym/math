#!/usr/bin/env python3
"""Witt coordinate checks by exact integer ghost components, then reduction."""
from random import Random


def plus(a, b):
    r = a.copy()
    for e, c in b.items():
        z = r.get(e, 0) + c
        if z:
            r[e] = z
        else:
            r.pop(e, None)
    return r


def scale(a, c):
    return {e: c * v for e, v in a.items() if c * v}


def prod(a, b):
    r = {}
    for e, x in a.items():
        for f, y in b.items():
            g = e + f
            r[g] = r.get(g, 0) + x*y
    return {e: v for e, v in r.items() if v}


def power(a, n):
    r = {0: 1}
    while n:
        if n & 1:
            r = prod(r, a)
        a = prod(a, a)
        n >>= 1
    return r


def red(a, p):
    return {e: v % p for e, v in a.items() if v % p}


def ghost(a, p):
    out = []
    for j in range(len(a)):
        r = {}
        for i in range(j + 1):
            r = plus(r, scale(power(a[i], p ** (j-i)), p ** i))
        out.append(r)
    return out


def back(g, p):
    a = []
    for j, w in enumerate(g):
        r = w.copy()
        for i, c in enumerate(a):
            r = plus(r, scale(power(c, p ** (j-i)), -(p ** i)))
        size = p ** j
        assert all(v % size == 0 for v in r.values())
        a.append({e: v // size for e, v in r.items()})
    return [red(v, p) for v in a]


def combine(a, b, p, sign=1):
    assert len(a) == len(b)
    return back([plus(u, scale(v, sign))
                 for u, v in zip(ghost(a, p), ghost(b, p))], p)


def fp(a, p):
    return [{e*p: c for e, c in u.items()} for u in a]


def V(a):
    return [{}] + a


def teich(a, n):
    return [a] + [{} for _ in range(n-1)]


def wp(a, p):
    return combine(fp(a, p), a, p, -1)


def pmult(a, p):
    z = [{} for _ in a]
    for _ in range(p):
        z = combine(z, a, p)
    return z


def fixtures():
    rng = Random(8091)
    nt = ni = nv = nc = no = 0
    for p, bound in ((2, 4), (3, 3), (5, 3)):
        for n in range(1, bound + 1):
            for trial in range(20):
                def random_series():
                    a = {e: rng.randrange(p)
                         for e in rng.sample(range(-6, 0), rng.randrange(0, 3))}
                    return red(a, p)
                a = [random_series() for _ in range(n)]
                b = [random_series() for _ in range(n)]
                w = wp(a, p)
                zero = [{} for _ in range(n)]
                carried = zero
                for j, x in enumerate(a):
                    carried = combine(carried, [{} for _ in range(j)] + teich(x, n-j), p)
                assert carried == a
                nt += 1
                assert pmult(a, p) == V(fp(a[:-1], p))
                ni += 1
                if n > 1:
                    assert combine(V(a[:-1]), V(b[:-1]), p) == V(combine(a[:-1], b[:-1], p))
                    assert wp(V(a[:-1]), p) == V(wp(a[:-1], p))
                    nv += 2
                for j in range(n):
                    prefix = a[:j]
                    altered = prefix + [random_series() for _ in range(n-j)]
                    w2 = wp(altered, p)
                    c1 = plus(w[j], scale(plus(fp(a, p)[j], scale(a[j], -1)), -1))
                    c2 = plus(w2[j], scale(plus(fp(altered, p)[j], scale(altered[j], -1)), -1))
                    assert red(c1, p) == red(c2, p)
                    assert all(e < 0 for e in red(c1, p))
                    nc += 1
                if trial == 0:
                    a1 = teich({0: 1}, n)
                    for j in range(n):
                        assert a1 == [{}]*j + [{0: 1}] + [{}]*(n-j-1)
                        assert wp(a1, p) == zero
                        a1 = pmult(a1, p)
                        no += 1
                    assert a1 == zero
    return nt, ni, nv, nc, no


def main():
    print("Ghost coordinate panels / multiplication / Verschiebung checks / triangular carries / constant orders:",
          *fixtures())


if __name__ == "__main__":
    main()
