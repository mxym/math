#!/usr/bin/env python3
"""Finite truth-table checks for all prescribed-degree bent extremizers."""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from math import prod
from random import Random

I2, R, R2, S, LOWER, UPPER = (9, 14, 7, 6, 13, 11)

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
    return found, sum(all(x in I for x in rows) for rows in found)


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


def full_span(B):
    W = [0]
    for b in B:
        W += [a^b for a in W]
    return frozenset(W)


def L(n):
    return prod(2**j+1 for j in range(1,n+1))


def verify_truth(f, expected, no_low=False):
    n = len(f).bit_length()-1
    m,N = n//2,1<<n
    d,K,rad = top(f)
    F = walsh(f)
    assert all(abs(s)==1<<m for s in F)
    g = [int(s<0) for s in F]
    assert walsh(g)==[(-1 if y else 1)*(1<<m) for y in f]
    Mrows, low = direct_subspaces(f,m,rad)
    assert bool(low) != no_low
    M = [full_span(B) for B in Mrows]
    dual_rows,_ = direct_subspaces(g,m,set())
    D = {full_span(B) for B in dual_rows}
    assert len(M)==expected and len(D)==expected
    per = [[a for a in range(N) if not parity(a&b)] for b in range(N)]
    def ann(S):
        A = set(range(N))
        for b in S:
            A.intersection_update(per[b])
        return frozenset(A)
    assert {ann(B) for B in Mrows}==D

    all_ones = (1<<N)-1
    Q = [(1<<i,all_ones//((1<<(1<<i))+1)) for i in range(n)]
    p = sum(t<<i for i,t in enumerate(f))
    def shift(x,a):
        while a:
            b = a&-a
            a ^= b
            s,B = Q[b.bit_length()-1]
            x = ((x&B)<<s)|((x>>s)&B)
        return x
    profiles = Counter()
    def cls(a):
        u = p^shift(p,a)
        P = frozenset(b for b in range(N) if shift(u,b)==u)
        r = n-(len(P).bit_length()-1)
        if a not in rad:
            assert r>=d
            B = ann(P)
            assert len(B)==1<<r
            count = sum(a in S for S in M)
            assert count==sum(B<=T for T in D)
            assert count <= (L(m-r) if r<=m else 0)
            profiles[r] += 1
    for a in range(1,N):
        cls(a)

    # Direct occupancy of drawn fixed M-subspaces on the dual side.
    rng = Random(26356+n+d)
    U = list(D)
    draws = 0
    for r in range(m+1):
        for _ in range(min(16,len(U))):
            T = rng.choice(U)
            B = [0]
            for _ in range(r):
                a = rng.choice(sorted(T-set(B)))
                B += [a^b for b in B]
            B = frozenset(B)
            assert sum(B<=S for S in U) <= L(m-r)
            draws += 1
    pred = L(m-d)*(1+((1<<d)-1)*(1<<(m-d+1)))
    assert expected <= pred
    if no_low:
        assert expected < pred
    return (n,d,expected,low,dict(sorted(profiles.items())),draws)


def monomial(m,d):
    low = (1<<m)-1
    act = (1<<d)-1
    return [parity((i&low)&(i>>m)) ^ int(((i>>m)&act)==act)
            for i in range(1 << (2*m))]


def inverse_family(m):
    low = (1<<m)-1
    return [parity((i&low)&(((i>>m)&~7)|inv3((i>>m)&7)))
            for i in range(1<<(2*m))]


def rank_bit(B):
    bases = {}
    for a in B:
        while a:
            i=a.bit_length()-1
            if i in bases:
                a^=bases[i]
            else:
                bases[i]=a
                break
    return len(bases)


def counts_labeled():
    n,m,d = 6,3,3
    pairs = list(combinations(range(n),2))
    ns=iso=0
    for a in range(1<<len(pairs)):
        B = [0]*n
        for i,(j,k) in enumerate(pairs):
            if (a>>i)&1:
                B[j] ^= 1<<k
                B[k] ^= 1<<j
        if rank_bit(B)==n:
            ns += 1
            iso += int(all(B[i]&7==0 for i in range(3)))
    gl = lambda t: prod((1<<t)-(1<<j) for j in range(t))
    sp = (1<<(m*m))*prod((1<<(2*j))-1 for j in range(1,m+1))
    assert ns*sp==gl(n)
    planes = gl(n)//(gl(m)**2*(1<<(m*m)))
    assert ns*L(m)==planes*iso and iso==gl(m)*(1<<(m*(m-1)//2))
    return ns,iso,planes,ns*L(m)*(1<<(n+1))


if __name__=="__main__":
    cases = [(monomial(3,3),15,False),
             (monomial(4,3),87,False),
             (monomial(4,4),31,False),
             (monomial(5,3),855,False),
             (monomial(5,4),183,False),
             (monomial(5,5),63,False),
             (family(4,[R,I2,S,S]),3,True),
             (family(4,[S,I2,R,R]),3,True),
             (inverse_family(3),1,True),
             (inverse_family(4),3,True),
             (inverse_family(5),15,True)]
    print("PASS (n,degree,maximal-M,low-chart,high-period-codims,flags):")
    for f,e,nl in cases:
        print(verify_truth(f,e,nl))
    print("PASS labeled extremal count:",counts_labeled())
