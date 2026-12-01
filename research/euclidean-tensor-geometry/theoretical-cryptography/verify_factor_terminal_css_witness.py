#!/usr/bin/env python3
"""Exact short CSS obstruction for the true four-bank terminal readout."""
from collections import defaultdict
from functools import lru_cache


def parity(x):
    return x.bit_count() & 1


def bit(g):
    return sum(1 << i for i in g)


def sub(mask):
    y = mask
    while True:
        yield y
        if not y:
            break
        y = (y - 1) & mask


def original_tables(n):
 from random import Random
 from itertools import combinations
 rng=Random(2026113000+n)
 for j in range(200000):
  edges=set();M=[]
  for k in range(3):
   a=list(range(n));rng.shuffle(a);T=[tuple(a[i:i+3]) for i in range(0,n,3)]
   P={tuple(sorted(z)) for g in T for z in combinations(g,2)}
   if P&edges:break
   edges|=P;M.append(T)
  if len(M)==3:return [[bit(g) for g in T] for T in M]
 raise ValueError("no fixture")


def pi(x):
 a=(x>>6)&1;b=(x>>14)&1
 u=((x>>16)&1)^(a&((x>>9)&1));v=((x>>12)&1)^(((x>>11)&1)&b)
 g=((x>>10)&1)^(u&v);z=g&((x&1)^(((x>>1)&1)&((x>>15)&1)))
 return x^512^(z<<11)^((z&b)<<12)^(a<<16)^(g<<17)



N = 18
F = (1 << N) - 1
TABLE = original_tables(N)


def chart(h, j):
    hh = h ^ (F if j & 1 else 0)
    return [(g & hh, g & (F ^ hh)) for g in TABLE[j % 3]]


# Independent literal local Walsh-conjugation formula. For any input x,
# the coefficient for output x XOR d is a Walsh coefficient of the
# sign restricted to the input's non-Fourier label.
@lru_cache(None)
def local(U, C, label):
    k = U.bit_count()
    # Integral fast scale: 1 on a Toffoli and 2 on a pair reflection.
    scale = 1 << (k - 1)
    ans = []
    for d in sub(U):
        v = sum((-1) ** ((x == U and label == C) ^ parity(x & d))
                for x in sub(U))
        assert v * scale % (1 << k) == 0
        a = v * scale // (1 << k)
        if a:
            ans.append((d, a))
    return tuple(ans), scale


def apply(values, gates):
    out, scale = values, 1
    for U, C in gates:
        V = defaultdict(int)
        for x, a in out.items():
            moves, s = local(U, C, x & C)
            for d, b in moves:
                V[x ^ d] += a * b
        scale *= s
        out = {x: a for x, a in V.items() if a}
    return out, scale


def detector(x, h):
    # Actual physical one-wire detector in this frame.
    t = 1 << (N // 2)
    return (x ^ t, 1) if h & t else (x, (-1) ** bool(x & t))


@lru_cache(None)
def literal_last3(h, x):
    gates = [g for j in (7, 8, 9) for g in chart(h, j)]
    v, a = apply({x: 1}, gates)
    w = {}
    for y, c in v.items():
        z, s = detector(y, h)
        w[z] = s * c
    w, b = apply(w, reversed(gates))
    assert w == {pi(x): a * b}
    return pi(x)


@lru_cache(None)
def row(h, x):
    # M = 64 O. This verifier only requests the common x5=0 slice.
    assert not (x & 32)
    G = chart(h, 6)
    v, a = apply({x: 1}, G)
    assert all(not (z & 32) and not (pi(z) & 32) for z in v)
    assert len({pi(z) for z in v}) == len(v)
    w, b = apply({literal_last3(h,z): c for z, c in v.items()}, reversed(G))
    assert all(not (z & 32) and (64 * c) % (a * b) == 0
               for z, c in w.items())
    return {z: (64 * c) // (a * b) for z, c in w.items()}


def terms(h, x, y, u):
    # M (X^u Z^v) M column x, row y:
    # sign (-1)^(z dot v) is attached to the indicated index z.
    W = row(h, y)
    return sorted((z, a * W[z ^ u]) for z, a in row(h, x).items()
                  if z ^ u in W)


def verify(h):
    x = 262047
    # If v has bit 9, both entries are nonzero. Their displacements
    # differ by bit 9, so one definitely anticommutes with Z^v.
    q0 = terms(h, x, 129439, 0)
    q1 = terms(h, x, 129951, 0)
    assert q0 == [(261535, -256), (262047, 256)]
    assert q1 == [(261535, 256), (262047, -256)]
    assert (x ^ 129439) ^ (x ^ 129951) == 512
    assert q0[0][0] ^ q0[1][0] == 512

    # Basis inclusion now forces X^512 in the diagonal algebra.
    # Conjugating it has two observed shifts whose sum is 16384.
    a, b, e, u = 102996, 251476, 235092, 512
    c0 = sum(c for z, c in terms(h, a, b, u))
    c1 = sum(c for z, c in terms(h, a, e, u))
    assert (c0, c1) == (512, -1536)
    assert (a ^ b) ^ (a ^ e) == 16384

    # X^16384 must then be diagonal too, but it does not commute
    # with its own conjugate. Both tested entries are in this slice.
    y, u = 78239, 16384
    m0 = sum(c for z, c in terms(h, x, y, u))
    m1 = sum(c for z, c in terms(h, x ^ u, y ^ u, u))
    assert (m0, m1) == (768, -768)
    return tuple(map(len,(q0,q1))), (c0,c1), (m0,m1)


if __name__ == "__main__":
    assert __debug__
    assert TABLE == [[4354, 132608, 10244, 104, 49168, 65665],
                     [22528, 66112, 32771, 1044, 131208, 8480],
                     [536, 41088, 16418, 133121, 324, 70656]]
    for h in (53186, 53194):
        print("actual 18/10 four-bank readout", h, verify(h))
    print('literal last-three-bank queried columns:', literal_last3.cache_info().misses, 'four-bank queried columns:', row.cache_info().misses)
