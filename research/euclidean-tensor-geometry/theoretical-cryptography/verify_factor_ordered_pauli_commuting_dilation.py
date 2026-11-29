#!/usr/bin/env python3
"""Exact finite checks for the ordered commuting dilation (stdlib only)."""
from itertools import product
from random import Random


def parity(x):
    return x.bit_count() & 1


def mul(a, b):
    x, z, k = a
    y, w, l = b
    return x ^ y, z ^ w, (k + l + 2 * parity(z & y)) % 4


def comm(a, b):
    return parity((a[0] & b[1]) ^ (a[1] & b[0]))


def combine(a, b, n):
    return a[0] | (b[0] << n), a[1] | (b[1] << n), (a[2] + b[2]) % 4


def rank_factor(ps):
    m = len(ps)
    rows = [sum(comm(ps[i], ps[j]) << j for j in range(i)) for i in range(m)]
    # Independent implementation by enumerating all span coordinates at small m.
    coords, row_ids, basis = {0: 0}, [], []
    for i, row in enumerate(rows):
        if row not in coords:
            shift = 1 << len(basis)
            coords.update({y ^ row: v ^ shift for y, v in tuple(coords.items())})
            row_ids.append(i)
            basis.append(row)
    x = [sum(((b >> j) & 1) << i for i, b in enumerate(basis)) for j in range(m)]
    z = [coords[row] for row in rows]
    assert all(parity(z[i] & x[j]) == ((rows[i] >> j) & 1)
               for i, j in product(range(m), repeat=2))
    return rows, row_ids, x, z, len(basis)


def word(qs, a):
    w = (0, 0, 0)
    for j, q in enumerate(qs):
        if a >> j & 1:
            w = mul(w, q)
    return w


def bilinear(rows, a, b):
    return sum(parity(row & b) for j, row in enumerate(rows) if a >> j & 1) % 2


def test_words(ps):
    m = len(ps)
    rows, row_ids, x, z, r = rank_factor(ps)
    qs = list(zip(x, z, (0,) * m))
    assert all(mul(q, q) == (0, 0, 0) for q in qs)
    assert all(comm(qs[i], qs[j]) == comm(ps[i], ps[j])
               for i, j in product(range(m), repeat=2))
    words = [word(qs, a) for a in range(1 << m)]
    # Phase zero means the |0> to <+| matrix element is the same in every word.
    assert all(k == 0 for _, _, k in words)
    for a, b in product(range(1 << m), repeat=2):
        p, q, k = words[a ^ b]
        assert mul(words[a], words[b]) == (p, q, (k + 2 * bilinear(rows, a, b)) % 4)
    left = [sum(((v >> k) & 1) << j for k, j in enumerate(row_ids))
            for v in range(1 << r)]
    right = dict()
    for v in range(1 << m):
        right.setdefault(tuple(parity(rows[j] & v) for j in row_ids), v)
    assert len(right) == (1 << r)
    vs = list(right.values())
    if m:
        for ua, va in [(0, 0), ((1 << m) - 1, 1)]:
            aa, bb = [u ^ ua for u in left], [v ^ va for v in vs]
            signs = [[1 - 2 * (bilinear(rows, u, u) ^ bilinear(rows, u, v))
                      for v in bb] for u in aa]
            assert all(sum(a * b for a, b in zip(signs[i], signs[j]))
                       == ((1 << r) if i == j else 0)
                       for i, j in product(range(1 << r), repeat=2))
    return r, qs


# Exact coefficient a + b sqrt(2). One common denominator sqrt(2)^m.
def add(d, p, a, b):
    x, y = d.get(p, (0, 0))
    d[p] = x + a, y + b


def heis(ps, shifts, out):
    bag = {out: (1, 0)}
    for p, t in zip(ps, shifts):
        new = {}
        for q, (a, b) in bag.items():
            if not comm(p, q):
                add(new, q, 2*b, a)
            else:
                # cos(t*pi/4), sin(t*pi/4) have numerator +/-1 for odd t.
                c, s = (1 if t in (1, 7) else -1), (1 if t in (1, 3) else -1)
                add(new, q, c*a, c*b)
                x, z, k = mul(p, q)
                add(new, (x, z, (k - 1) % 4), s*a, s*b)
        bag = new
    A = B = 0
    for (x, z, k), (a, b) in bag.items():
        if x == 0:
            assert k in (0, 2)
            A += (1-k)*a
            B += (1-k)*b
    return A, B


def commuting_heis(ps, shifts, q):
    # Each fixed observable has only one active set. Its conjugate
    # is one product of Clifford rotations, applied here by dense branching
    # intentionally independently of the standard efficient overlap algorithm.
    w = {q: (1, 0)}
    for p, t in zip(ps, shifts):
        nw = {}
        for a, (b, c) in w.items():
            if comm(p, q):
                f = 1 if t in (1, 7) else -1
                g = 1 if t in (1, 3) else -1
                x, z, k = mul(p, a)
                add(nw, a, f*b, f*c)
                add(nw, (x, z, (k+3) % 4), g*b, g*c)
            else:
                add(nw, a, 2*c, b)
        w = nw
    return tuple(sum((1-k)*bc[j] for (x,z,k), bc in w.items() if x == 0)
                 for j in range(2))


def main():
    rng = Random(228)
    reps, readouts, maxrank = 0, 0, 0
    for n in (1, 2, 3):
        axes = [(x,z,parity(x & z) + sign)
                for x,z,sign in product(range(1 << n), range(1 << n), (0,2))]
        for m in range(7):
            for i in range(12):
                ps = rng.choices(axes, k=m)
                r, qs = test_words(ps)
                reps += 1
                maxrank = max(maxrank, r)
                ext = [combine(p,q,n) for p,q in zip(ps,qs)]
                assert all(not comm(a,b) for a,b in product(ext, repeat=2))
                ts = rng.choices((1,3,5,7), k=m)
                for out in rng.choices(axes, k=2):
                    want = heis(ps, ts, out)
                    summed = [0, 0]
                    for v in range(1 << r):
                        joined = combine(out, (v,0,0), n)
                        got = commuting_heis(ext, ts, joined)
                        assert got == heis(ext, ts, joined)
                        summed[0] += got[0]
                        summed[1] += got[1]
                    assert tuple(summed) == want
                    readouts += 1
    for m in range(2,13):
        ps = [(1,0,0) if j % 2 == 0 else (0,1,0) for j in range(m)]
        _, _, _, _, r = rank_factor(ps)
        assert r == m-1
        assertsym = [sum(comm(ps[i], ps[j]) << j for j in range(m)) for i in range(m)]
        assert len(set(assertsym)) == 2 and all(assertsym)
    print("PASS: %d word/Gram checks; %d exact readouts; maximum random r=%d"
          % (reps, readouts, maxrank))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run in normal Python mode, without -O")
    main()
