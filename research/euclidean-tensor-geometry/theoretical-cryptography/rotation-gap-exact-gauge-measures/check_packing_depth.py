#!/usr/bin/env python3
"""Exact packing transfers and lower-gap translations at finite depths."""

from fractions import Fraction as F
from itertools import combinations
from random import Random


def finite_packings():
    rng = Random(1163)
    balls = antichains = disjoint_pairs = 0
    for p, q, M in ((13, 37, 22), (19, 43, 28), (31, 67, 37), (55, 89, 52)):
        cuts = sorted(range(1, M+1), key=lambda j: (j*p)%q)
        w = {j: (j*j + p*j + 11) % 91 + 2 for j in cuts}
        tail = {j: sum(w[k] for k in range(j, M+1)) for j in range(1, M+2)}
        values = [0]
        signatures = [frozenset()]
        for j in cuts:
            values.append(values[-1]+w[j])
            signatures.append(signatures[-1]|{j})
        partition = {}
        for n in range(1, M+2):
            first = set(range(1, n))
            group = {}
            for i, sig in enumerate(signatures):
                group.setdefault(sig & first, []).append(i)
            assert len(group) == n
            partition[n] = list(group.values())
        for m in range(1, M):
            r = (F(tail[m])+tail[m+1])/2
            for cylinder in partition[m+2]:
                for i in cylinder:
                    assert values[cylinder[-1]]-values[i] < r
                    assert values[i]-values[cylinder[0]] < r
                    balls += 1

        # Draw varying-depth antichains from nested genuine cylinders.
        for _ in range(48):
            active = [(1, partition[1][0])]
            picked = []
            while active:
                n, c = active.pop()
                if n >= 2 and (n == M+1 or rng.randrange(6) == 0):
                    i = rng.choice(c)
                    radius = F(min(w[j] for j in range(1, n)), 3)
                    picked.append((i, n, radius))
                else:
                    descendants = [cc for cc in partition[n+1] if cc[0] in c]
                    assert sorted(i for cc in descendants for i in cc) == c
                    active.extend((n+1, cc) for cc in descendants)
            for (i, n, r), (i2, n2, r2) in combinations(picked, 2):
                j = min(signatures[i]^signatures[i2])
                assert j < min(n, n2)
                assert r+r2 <= F(2*w[j], 3) < abs(values[i]-values[i2])
                disjoint_pairs += 1
            antichains += 1
    return balls, antichains, disjoint_pairs


def conv(digits):
    out = [(0, 1)]
    p, q, pp, qq = 0, 1, 1, 0
    for a in digits:
        p, q, pp, qq = a*p+pp, a*q+qq, p, q
        out.append((p, q))
    return out


def spacings(p, Q, n):
    cuts = sorted((j*p)%Q for j in range(n))
    assert 0 == cuts[0] and len(set(cuts)) == n
    return cuts, [((y-x), x) for x, y in zip(cuts, cuts[1:]+[Q])]


def lower_gaps():
    exact_minima = shifted_gaps = cluster_gaps = 0
    for digits in ([1]*18, [2]*13, [2, 3, 1, 2]*4):
        conver = conv(digits)
        p, Q = conver[-1]
        for k in range(2, 7):
            pk, qk = conver[k]
            err = abs(qk*p-pk*Q)
            assert 0 < 2*err < Q
            for n in range(qk+1, conver[k+1][1]+1):
                _, gaps = spacings(p, Q, n)
                assert min(gaps)[0] == err
                exact_minima += 1
        for n in range(33, 221, 5):
            _, original = spacings(p, Q, n)
            length, start = min(original)
            v = n//7
            starts = sorted((start+j*p)%Q for j in range(v))
            assert all(y-x>=length for x, y in zip(starts, starts[1:]+[starts[0]+Q]))
            active = set(spacings(p, Q, n+v)[0])
            for s in starts:
                assert s in active and (s+length)%Q in active
                shifted_gaps += 1
    for a in (51, 177, 513, 1320):
        conver = conv([2, 2, 3, a, 1, 2, 1, 1])
        p, T = conver[-1]
        p0, q = conver[3]
        Q = conver[4][1]
        n, v = Q//8, Q//16
        assert v+q < n < Q
        epsilon = q*p-p0*T
        geom = set(spacings(p, T, n)[1])
        for j in range(v):
            residue = (j*p if epsilon>0 else (j+q)*p)%T
            assert (abs(epsilon), residue) in geom
            cluster_gaps += 1
        assert F(1, 8) >= F(n*abs(epsilon), T)
        assert F(v*abs(epsilon), T) >= F(1, 64)
    return exact_minima, shifted_gaps, cluster_gaps


if __name__ == "__main__":
    b, a, p = finite_packings()
    m, s, c = lower_gaps()
    print("ball-cylinder inclusions / antichains / separated ball pairs:", b, a, p)
    print("minimum gaps at direct depths / forward translations / clustered gaps:", m, s, c)
