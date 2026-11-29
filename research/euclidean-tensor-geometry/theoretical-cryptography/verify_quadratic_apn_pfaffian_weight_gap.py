#!/usr/bin/env python3
"""Exact finite checks for the Pfaffian weight/derivative argument."""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from math import comb
from random import Random

RNG = Random(52984)

def rank(rows, n):
    rows = list(rows)
    i = 0
    for j in range(n):
        s = next((s for s in range(i, len(rows)) if (rows[s] >> j) & 1), None)
        if s is None:
            continue
        rows[i], rows[s] = rows[s], rows[i]
        for s in range(i+1, len(rows)):
            if (rows[s] >> j) & 1:
                rows[s] ^= rows[i]
        i += 1
    return i

def pf(rows):
    @lru_cache(None)
    def rec(m):
        if not m:
            return 1
        j = m & -m
        m ^= j
        rest = rows[j.bit_length()-1] & m
        out = 0
        while rest:
            a = rest & -rest
            out ^= rec(m ^ a)
            rest ^= a
        return out
    return rec((1 << len(rows))-1)

def fmul(a, b, mod):
    out, top = 0, 1 << (mod.bit_length()-1)
    while b:
        if b & 1:
            out ^= a
        b >>= 1
        a <<= 1
        if a & top:
            a ^= mod
    return out

def fwht(vals):
    vals = list(vals)
    j = 1
    while j < len(vals):
        for a in range(0, len(vals), 2*j):
            for b in range(a, a+j):
                vals[b], vals[b+j] = vals[b]+vals[b+j], vals[b]-vals[b+j]
        j <<= 1
    return vals

def degree(vals, m):
    vals = list(vals)
    for i in range(m):
        for j in range(1 << m):
            if (j >> i) & 1:
                vals[j] ^= vals[j ^ (1 << i)]
    return max((i.bit_count() for i,v in enumerate(vals) if v), default=-1)

def gold():
    masks = walsh = directions = 0
    for n,mod in [(4,0x13), (6,0x43), (8,0x11b)]:
        d = 1 << n
        pow3 = [fmul(fmul(x,x,mod),x,mod) for x in range(d)]
        for a in range(1,d):
            assert len({fmul(a,x,mod) for x in range(d)}) == d
        multiplicity = [0]*d
        coranks = []
        for y in range(d):
            f = [(y & z).bit_count() & 1 for z in pow3]
            rows = [sum((f[(1<<i)^(1<<j)] ^ f[1<<i] ^ f[1<<j] ^ f[0]) << j
                        for j in range(n)) for i in range(n)]
            c = n-rank(rows,n)
            assert pf(rows) == (c == 0)
            w = fwht(1-2*v for v in f)
            assert set(map(abs,w)) <= {0, 1 << ((n+c)//2)}
            assert sum(x != 0 for x in w) == 1 << (n-c)
            if y:
                coranks.append(c)
                for a in range(1,d):
                    multiplicity[a] += all((r & a).bit_count() % 2 == 0 for r in rows)
            masks += 1
            walsh += d
        assert set(multiplicity[1:]) == {1}
        assert Counter(coranks) == {0: 2*(d-1)//3, 2: (d-1)//3}
        assert (((d-1)//3) % 4) == 1
        if n >= 6:
            assert (d-1)//3 >= 2*(1 << (n//2)) + 1
        p = [1] + [int(c > 0) for c in coranks]
        assert degree(p,n) <= n//2
        directions += d-1
    return masks, walsh, directions

# A squarefree nilpotent polynomial in z is encoded by its set of monomial masks.
# Evaluating A(t+z) there reads every squarefree derivative at t.
def pmul(p, q):
    out = set()
    for i in p:
        for j in q:
            if not i & j:
                v = i | j
                out.symmetric_difference_update((v,))
    return out

def local_pf(a, t, k):
    n = len(a)
    rows = [[((v >> 1) & t).bit_count() % 2 ^ (v & 1) for v in row] for row in a]
    rows = [sum(e << j for j,e in enumerate(row)) for row in rows]
    forms = [[{1 << i for i in range(k) if (v >> (i+1)) & 1}
              ^ ({0} if (rows[i] >> j) & 1 else set())
              for j,v in enumerate(row)] for i,row in enumerate(a)]
    @lru_cache(None)
    def rec(S):
        if S == 0:
            return {0}
        ii = S & -S
        i = ii.bit_length()-1
        S ^= ii
        out = set()
        rem = S
        while rem:
            jj = rem & -rem
            j = jj.bit_length()-1
            if forms[i][j]:
                out ^= pmul(forms[i][j],rec(S ^ jj))
            rem ^= jj
        return out
    P = rec((1 << n)-1)
    c = n-rank(rows,n)
    assert (0 in P) == (c == 0) == bool(pf(rows))
    assert all(2*J.bit_count() >= c for J in P)
    return c,P

def family(k, delta):
    n = 2*k
    a = [[0]*n for _ in range(n)]
    if delta:
        # A random invertible affine reparametrization of the k diagonal pairs.
        while True:
            V = RNG.sample(range(1,1 << k),k)
            if rank(V,k) == k:
                break
        for i,v in enumerate(V):
            a[2*i][2*i+1] = a[2*i+1][2*i] = (v << 1) | RNG.randrange(2)
        # Congruence by row/column elementary shears.
        for _ in range(3*n):
            i,j = RNG.sample(range(n),2)
            for l in range(n):
                a[i][l] ^= a[j][l]
            for l in range(n):
                a[l][i] ^= a[l][j]
        assert all(a[i][i] == 0 for i in range(n))
    else:
        for i,j in combinations(range(n),2):
            a[i][j] = a[j][i] = RNG.randrange(1 << (k+1))
    return a

def delta_moments(deformations):
    size = len(deformations)
    k = size.bit_length()-1
    assert sum(0 in g for g in deformations) == 1
    num = 0
    for J in range(size):
        for I in range(size):
            if I.bit_count() <= J.bit_count():
                term = sum(J in g and not (I & ~t) for t,g in enumerate(deformations)) & 1
                assert term == (I == J)
                num += 1
    return num

def derivative_checks():
    pats = moments = vanishing = 0
    for k in range(2,7):
        for typ,rep in [(True,5),(False,10 if k<=4 else 1)]:
            for _ in range(rep):
                a = family(k,typ)
                rows = [local_pf(a,t,k) for t in range(1<<k)]
                p = [int(0 not in g) for c,g in rows]
                assert degree(p,k) <= k
                pats += 1
                vanishing += (1 << k)**2
                if typ:
                    moments += delta_moments([g for c,g in rows])
                    for h in range(k+1):
                        assert sum(c<=2*h for c,g in rows) == sum(comb(k,i) for i in range(h+1))
    return pats,moments,vanishing

def ordinary_extension():
    tests = 0
    for k in range(2,8):
        for _ in range(3):
            root = RNG.randrange(1 << k)
            # The delta as an ordinary multilinear polynomial plus polynomials
            # vanishing on the cube but with generally nonzero ordinary derivatives.
            P = dict.fromkeys((tuple((j >> i) & 1 for i in range(k))
                               for j in range(1 << k) if (j & root) == root),1)
            for _ in range(2*k):
                b = tuple(RNG.choices(range(k), k=RNG.randrange(k-1)))
                i = RNG.randrange(k)
                u = [b.count(j) for j in range(k)]
                u[i] += 1
                P[tuple(u)] = 1 ^ P.get(tuple(u),0)
                u[i] += 1
                P[tuple(u)] = 1 ^ P.get(tuple(u),0)
            P = [e for e,c in P.items() if c]
            deformations = [set() for _ in range(1<<k)]
            for J in range(1 << k):
                for e in P:
                    if any(((J >> i) & 1) and not (e[i] & 1) for i in range(k)):
                        continue
                    support = sum((e[i]-((J >> i)&1)>0) << i for i in range(k))
                    for t in range(1 << k):
                        if not support & ~t:
                            deformations[t].symmetric_difference_update((J,))
            assert [t for t,g in enumerate(deformations) if 0 in g] == [root]
            tests += delta_moments(deformations)
    return tests

def geometry_capacity():
    geometry = 0
    for k in range(3,9):
        d = 1 << k
        p = 1
        S = set(range(d))
        affine = {p ^ (j << k) for j in range(d)}
        support = S ^ affine
        assert len(support) == 2*d-2 and 0 in support
        assert degree([int(x in support) for x in range(d*d)],2*k) == k
        assert d % 4 == 0 and (2*d-2) % 4 == 2
        geometry += len(support)
    for k in range(3,201):
        d = 1 << k
        if k % 2:
            assert (2*d-3)*(d//2-1) < d*d-1
            assert (2*d-1)+(2*d-4)*(d//2-1) < d*d-1
            assert d*d//4-1+(2*d-4)*(d//8-1) < d*d-1
        else:
            assert d*d//4-1+(2*d-4)*(d//4-1) < d*d-1
            h = 2 + (d+comb(k,k//2))//2
            assert h*(d-1)+(2*d-3-h)*(d//4-1) < d*d-1
    cases = [17+4*i for i in range(1,18)]
    assert [i for i,n in enumerate(cases,1) if n < 33] == [1,2,3]
    return geometry,198,len(cases)

if __name__ == "__main__":
    print("PASS Gold masks/Walsh/directions:", *gold())
    print("PASS affine pencils/moments/squarefree multiplicities:", *derivative_checks())
    print("PASS repeated-monomial derivative moments:", ordinary_extension())
    print("PASS two-flat support/capacity dimensions/eight-bit candidates:", *geometry_capacity())
