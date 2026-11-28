#!/usr/bin/env python3
"""Exact critical-window algorithm checked by a separate period sweep."""
from fractions import Fraction as F
from functools import reduce
from math import gcd, lcm, prod
from random import Random


def fl(x):
    return x.numerator // x.denominator


def prefix_ratios(pq):
    values = [F(1)]
    for p, q in pq:
        values.append(values[-1]*F(p, q))
    return values


def normalize(A):
    out = []
    for l, r in sorted(A):
        if l >= r:
            continue
        if out and l <= out[-1][1]:
            out[-1] = (out[-1][0], max(r, out[-1][1]))
        else:
            out.append((l, r))
    return out


def intersect(A, B):
    i = j = 0
    out = []
    while i < len(A) and j < len(B):
        l, r = A[i]
        u, v = B[j]
        if max(l, u) < min(r, v):
            out.append((max(l, u), min(r, v)))
        if r <= v:
            i += 1
        else:
            j += 1
    return normalize(out)


def sweep(pq, phases, widths):
    R = prefix_ratios(pq)
    T = lcm(*(x.denominator for x in R))
    out = [(F(0), F(T))]
    for r, s, w in zip(R, phases, widths):
        assert (r*T).denominator == 1
        nxt = [((m+s)/r, (m+s+w)/r) for m in range(int(r*T))]
        out = intersect(out, nxt)
    return T, out


def crt(r, M, a, b):
    d = gcd(M, b)
    if (a-r) % d:
        return None
    if b == d:
        return r, M
    m = b//d
    k = ((a-r)//d * pow(M//d, -1, m)) % m
    return (r+M*k) % (M*m), M*m


def angular(pq, phases, widths):
    # Store local angular image intervals, not preimages in terminal space.
    # Later bits are fixed separately on each interval.
    Qprev = [1]+[q for _, q in pq]
    pieces = [(F(0), Qprev[-1]*widths[-1], ())]
    ints = []
    for i, (p, q) in reversed(list(enumerate(pq))):
        gamma = F(Qprev[i], p)
        alpha = p*phases[i]-q*phases[i+1]
        a = fl(alpha)
        alpha -= a
        ints.insert(0, a)
        new = []
        for lo, hi, word in pieces:
            for l, r, bit in ((lo, min(hi, alpha), 1),
                              (max(lo, alpha), hi, 0)):
                if l < r:
                    low = gamma*(l+bit-alpha)
                    high = min(gamma*(r+bit-alpha), Qprev[i]*widths[i])
                    if low < high:
                        new.append((low, high, (bit,)+word))
        assert len(new) <= len(pq)-i+1
        assert len({w for _, _, w in new}) == len(new)
        pieces = new
    return pieces, ints


def solve(pq, phases, widths):
    pieces, ints = angular(pq, phases, widths)
    T = lcm(*(x.denominator for x in prefix_ratios(pq)))
    out = []
    for l, r, word in pieces:
        P = Q = 1
        C = 0
        mr, modulus = 0, 1
        for (p, q), a, b in zip(pq, ints, word):
            C, P, Q = p*C+(a+b)*Q, p*P, q*Q
            d = gcd(P, Q)
            if C % d:
                break
            mod_i = Q//d
            aa = 0 if mod_i == 1 else ((-C//d)*pow(P//d, -1, mod_i)) % mod_i
            ans = crt(mr, modulus, aa, mod_i)
            if ans is None:
                break
            mr, modulus = ans
        else:
            assert modulus == T
            out.append((mr+phases[0]+l, mr+phases[0]+r))
    return T, normalize(out)


def tests():
    rand = Random(5512026)
    total = cancelled = full_nonempty = 0
    allowed = [(p, q) for p in range(1, 6) for q in range(1, 6) if gcd(p, q) == 1]
    for _ in range(1200):
        n = rand.randint(1, 4)
        pq = [rand.choice(allowed) for _ in range(n)]
        Qprev = [1] + [q for _, q in pq]
        caps = [min(F(1, p), F(1, Qprev[i]))
                for i, (p, q) in enumerate(pq)] + [F(1, Qprev[-1])]
        widths = [cap*F(rand.randint(1, 4), 4) for cap in caps]
        if _ % 3 == 0:
            widths = caps
        phases = [(1-w)*F(rand.randrange(8), 7) for w in widths]
        T, out = solve(pq, phases, widths)
        assert len(out) <= n+1 and (T, out) == sweep(pq, phases, widths)
        good = all(gcd(prod(p for p, _ in pq[:i+1]), q) == 1
                   for i, (_, q) in enumerate(pq))
        assert good == (T == prod(Qprev))
        cancelled += not good
        if good and widths[-1] == caps[-1] and all(
                w == F(1, p) for w, (p, _) in zip(widths, pq)):
            assert sum(r-l for l, r in out)/T == prod(widths)
            full_nonempty += 1
        total += 1
    print(f"period sweeps={total}; cancellation schedules={cancelled}; full-volume panels={full_nonempty}")

    pq = [(3, 2), (5, 3)]
    widths = [F(1, 3), F(1, 5), F(1, 3)]
    assert solve(pq, [F(0)]*3, widths) == (2, [(F(0), F(2, 15))])
    assert solve(pq, [F(0), F(0), F(1, 3)], widths) == (2, [])
    sharp = []
    for n in range(1, 13):
        pq = [(3, 2)]*n
        s = [F(0)]*(n+1)
        w = [F(1, 3)]*n+[F(1, 2)]
        for i in range(n-1, -1, -1):
            # A suffix by itself has first scale 1 instead of q_{i};
            # rescale its first angular interval back by 2.
            current, _ = angular(pq[i+1:], s[i+1:], w[i+1:])
            gamma0 = 1 if i == n-1 else 2
            l, r, _ = current[0]
            alpha = gamma0*(l+r)/2
            x = 2*s[i+1]+alpha
            s[i] = (x-fl(x))/3
        T, cells = solve(pq, s, w)
        assert T == 2**n and len(cells) == n+1
        assert all(fl(l) != fl(u) for (l, _), (u, _) in zip(cells, cells[1:]))
        if n <= 7:
            assert sweep(pq, s, w) == (T, cells)
        sharp.append(len(cells))
    print(f"cancellation fixtures=2; sharp component counts={sharp}")


if __name__ == "__main__":
    tests()
