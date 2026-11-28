#!/usr/bin/env python3
"""Exact finite fixtures for the maximum-degree M-subspace theorem."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product


I2, R, R2, S, LOWER, UPPER = (9, 14, 7, 6, 13, 11)
GL2 = (I2, R, R2, S, LOWER, UPPER)


def parity(x):
    return x.bit_count() & 1


def pairing(B, x, y):
    return sum(((x >> i) & (y >> j) & (B >> (2*i+j)) & 1)
               for i in range(2) for j in range(2)) & 1


def xor(seq):
    a = 0
    for b in seq:
        a ^= b
    return a


def matrix_counts():
    planes = [(a,b) for a,b in combinations(range(1,16),2) if b < a^b]
    assert len(planes) == 35
    masks = {B: frozenset((a,b) for a,b in planes
                          if pairing(B,a&3,b>>2) == pairing(B,b&3,a>>2))
             for B in GL2}
    assert all(len(M) == 15 for M in masks.values())
    reports = {}
    for size in (2, 4, 8):
        hist = Counter()
        for inds in product(range(6), repeat=size):
            Bs = [GL2[i] for i in inds]
            if xor(Bs) not in GL2:
                continue
            E = set(Bs)
            count = len(set.intersection(*map(set,(masks[B] for B in E))))
            hist[count] += 1
        reports[size] = dict(sorted(hist.items()))
    assert set(reports[2]) == {5}
    assert set(reports[4]) == {3,5}
    assert set(reports[8]) == {2,3,5}
    return reports


def top(truth):
    n = len(truth).bit_length()-1
    tb = list(truth)
    for i in range(n):
        for j in range(1<<n):
            if j >> i & 1:
                tb[j] ^= tb[j^(1<<i)]
    deg = max(j.bit_count() for j, a in enumerate(tb) if a)
    S = {j for j, a in enumerate(tb) if a and j.bit_count() == deg}
    K = {v for v in range(1 << n)
         if not xor(1 << (s | i) for s in S for i in (1<<j for j in range(n))
                    if not (s & i) and v & i)}
    I = {v for v in range(1 << n)
         if not xor(1 << (s ^ i) for s in S for i in (1<<j for j in range(n))
                    if s & i and v & i)}
    return deg, K, I


def walsh(truth):
    a = [1-2*u for u in truth]
    j = 1
    while j < len(a):
        for k in range(0,len(a),2*j):
            for i in range(k,k+j):
                x,y = a[i],a[i+j]
                a[i],a[i+j] = x+y,x-y
        j *= 2
    return a


def direct_subspaces(truth, m, I):
    """Direct second derivatives; no top-degree rejection within RREF."""
    N = len(truth)
    n = N.bit_length()-1
    assert 1 << n == N and n == 2*m
    mask = (1 << N)-1
    offsets = [(1 << i, mask // ((1 << (1 << i))+1)) for i in range(n)]
    def translate(a, v):
        while v:
            b = v & -v
            step, low = offsets[b.bit_length()-1]
            a = ((a & low) << step) | ((a >> step) & low)
            v ^= b
        return a
    a = sum(t << i for i,t in enumerate(truth))
    diffs = [a ^ translate(a,v) for v in range(1 << n)]
    @lru_cache(None)
    def edge(a,b):
        return diffs[a] == translate(diffs[a],b)
    @lru_cache(None)
    def options(p, free):
        q, out = free, []
        while True:
            out.append((1 << p) | q)
            if q == 0:
                return out
            q = (q-1) & free
    found = []
    for pivots in combinations(range(n),m):
        free = ((1<<n)-1) ^ sum(1 << p for p in pivots)
        opts = [options(p, free & ~((1 << p)-1)) for p in pivots]
        def recurse(rows):
            if len(rows) == m:
                found.append(tuple(rows))
                return
            for row in opts[len(rows)]:
                if all(edge(min(a,row),max(a,row)) for a in rows):
                    recurse(rows+[row])
        recurse([])
    return len(found), sum(all(x in I for x in rows) for rows in found)


def family(m, matrices):
    t = m-2
    assert len(matrices) == 1 << t
    truth = []
    for v in range(1 << (2*m)):
        i = v & ((1 << t)-1)
        x,y,z = v >> t & 3, v >> (t+2) & 3, v >> (t+4)
        truth.append(parity(i&z) ^ pairing(matrices[z], x, y))
    return truth


def dot_plus(m, pi):
    return [parity((v & ((1<<m)-1)) & pi[v>>m]) ^ ((v>>m)==(1<<m)-1)
            for v in range(1<<(2*m))]


def inv3(a):
    if not a:
        return 0
    def mul(a,b):
        c = 0
        while b:
            if b & 1:
                c ^= a
            b >>= 1
            a <<= 1
            if a & 8:
                a ^= 11
        return c
    return next(b for b in range(1,8) if mul(a,b)==1)


def truth_fixtures():
    cases = [
        (3, family(3,[R,I2]), 5, 1, 1, 0),
        (4, family(4,[R,I2,I2,I2]), 5, 2, 2, 0),
        (4, family(4,[R,I2,S,S]), 3, 2, 2, 0),
        (4, family(4,[S,I2,R,R]), 3, 4, 4, 0),
        (5, family(5,[R,I2,I2,I2,S,S,LOWER,LOWER]), 2, 3, 3, 0),
        (3, dot_plus(3,list(range(8))), 15, 3, 3, 1),
        (4, dot_plus(4,list(range(16))), 31, 4, 4, 1),
        (5, dot_plus(5,list(range(32))), 63, 5, 5, 1),
        (4, dot_plus(4,[(x&8)|inv3(x&7) for x in range(16)]),3,4,4,1),
    ]
    counts = []
    for m,t,expected,k,i,irad in cases:
        assert all(abs(a)==1<<m for a in walsh(t))
        d,K,I = top(t)
        assert d==m and len(K)==1<<k and len(I)==1<<i
        got,rad = direct_subspaces(t,m,I)
        assert rad == irad and got == expected, (m, got)
        counts.append((m, got, rad))
    return counts


def cubic_orbits():
    S = [sum(1<<i for i in c) for c in combinations(range(5),3)]
    index = {s:i for i,s in enumerate(S)}
    moves = []
    for i,j in product(range(5),repeat=2):
        if i==j:
            continue
        moves.append([b ^ ((1 << index[(s ^ (1 << i)) | (1 << j)])
                            if ((s >> i) & 1) and not ((s >> j) & 1) else 0)
                      for s,b in [(s,1 << index[s]) for s in S]])
    def orbit(seed):
        seen, queue = {seed}, [seed]
        while queue:
            x = queue.pop()
            for move in moves:
                y = xor(move[i] for i in range(10) if (x >> i) & 1)
                if y not in seen:
                    seen.add(y)
                    queue.append(y)
        return seen
    a = 1 << index[0b00111]
    b = a | (1 << index[0b11001])
    O = [orbit(0), orbit(a), orbit(b)]
    assert all(not A.intersection(B) for A,B in combinations(O,2))
    assert sorted(map(len,O)) == [1,155,868]
    return tuple(map(len,O))


if __name__=="__main__":
    print("PASS all two/four/eight-site matrix tables:",matrix_counts())
    print("PASS direct whole truth tables and RREF derivatives:",truth_fixtures())
    print("PASS five-variable cubic GL orbits:",cubic_orbits())
