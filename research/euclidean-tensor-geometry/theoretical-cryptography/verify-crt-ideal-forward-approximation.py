#!/usr/bin/env python3
"""Generated finite checks for the CRT forward-counting identities.
Takes no input. Uses only synthetic small polynomial rings and graphs.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod
from random import Random

rng = Random(120714)


def subsets(n):
    return [tuple(i for i in range(n) if mask >> i & 1) for mask in range(1 << n)]


def pmul(a, b):
    out = 0
    while b:
        if b & 1:
            out ^= a
        b >>= 1
        a <<= 1
    return out


def ppow(a, e):
    out = 1
    for _ in range(e):
        out = pmul(out,a)
    return out


def prem(a, f):
    while a.bit_length() >= f.bit_length():
        a ^= f << (a.bit_length()-f.bit_length())
    return a


def independent(weights, edges):
    return sum(prod(weights[i] for i in U) for U in subsets(len(weights))
               if not any(i in U and j in U for i,j in edges))


def density_by_table(f, gens, rho):
    Q = 1 << (f.bit_length()-1)
    L = {0:F(1)}
    for a,r in zip(gens,rho):
        I = set(prem(pmul(a,x),f) for x in range(Q))
        P = {x: (1-r)/len(I)+(r if x==0 else 0) for x in I}
        next_ = {}
        for x,v in L.items():
            for y,w in P.items():
                z = x ^ y
                next_[z] = next_.get(z,F(0))+v*w
        L = next_
    return {x: Q*L.get(x,F(0)) for x in range(Q)}


def graph(v, s, rho, Q):
    m = len(s)
    weights = [(1-a)/a for a in rho]
    for j,r in enumerate(v):
        weights += [Q[j]-1]*r
    labels = [(j,r) for j,h in enumerate(v) for r in range(1,h+1)]
    edges = {(i,m+k) for k,(j,r) in enumerate(labels) for i in range(m) if s[i][j]<r}
    return weights, edges


def first_active(v, e, s, weights, edges):
    m = len(s)
    neigh = [tuple(i for i in range(m) if s[i][j]<=v[j]) for j in range(len(v)) if v[j]<e[j]]
    out = F(0)
    for plan in product(*neigh):
        yes, no = set(plan), set()
        for A,i in zip(neigh,plan):
            no.update(j for j in A if j<i)
        if no & yes:
            continue
        removed = yes | no | {r for i,r in edges if i in yes}
        W = list(i for i in range(len(weights)) if i not in removed)
        m2 = {j:i for i,j in enumerate(W)}
        out += prod(weights[i] for i in yes)*independent([weights[i] for i in W],
                    [(m2[i],m2[j]) for i,j in edges if i in m2 and j in m2])
    return out


def ring_checks():
    count = 0
    for Flist,e in (((2,3),(2,2)),((2,3,7),(1,1,1)),((2,7),(3,1))):
        f = 1
        for P,g in zip(Flist,e):
            f = pmul(f,ppow(P,g))
        Q = [1 << (P.bit_length()-1) for P in Flist]
        for _ in range(14):
            m = rng.randrange(1,5)
            s = [tuple(rng.randrange(g+1) for g in e) for _ in range(m)]
            rho = [F(rng.randrange(1,8),8) for _ in range(m)]
            gens = []
            for S in s:
                gen = 1
                for P,g in zip(Flist,S):
                    gen = pmul(gen,ppow(P,g))
                gens.append(prem(gen,f))
            L = density_by_table(f, gens, rho)
            assert L[0] == max(L.values())
            for x,density in L.items():
                v = [max(k for k in range(g+1) if prem(x,ppow(P,k))==0)
                     for P,g in zip(Flist,e)]
                weights,edges = graph(v,s,rho,Q)
                cert = first_active(v,e,s,weights,edges)*prod(rho)
                assert cert == density
                direct = F(0)
                for A in subsets(m):
                    u = tuple(min([g]+[s[i][j] for i in A]) for j,g in enumerate(e))
                    if all(h<=k for h,k in zip(u,v)):
                        direct += prod(1-a if i in A else a for i,a in enumerate(rho))*prod(q**h for q,h in zip(Q,u))
                assert direct == density
                count += 1
    return count


def greedy_activity(a, delta):
    P, pattern = F(1), []
    s = 0
    while True:
        D = 1+F(1,2**s)
        num = 0
        while P*D<=1+a:
            P *= D
            pattern.append(s)
            num += 1
        assert s==0 or num<=1
        if F(1,2**s)<=delta*a/(1+a):
            break
        s += 1
    assert (1-delta)*a <= P-1<=a
    return P-1, pattern


def weights_checks():
    for _ in range(300):
        a = F(rng.randrange(1,10000),rng.randrange(1,10000))*F(2)**rng.randrange(-250,251)
        greedy_activity(a,F(1,10**4))
    # Explicit unweighted gadget count, including both bipartition sides.
    cases = ((F(3),F(1,4)),(F(1),F(7,8)),(F(3,2),F(1,2)))
    for ls in cases:
        pairs = [greedy_activity(a,F(1,64)) for a in ls]
        ms = [len(p) for a,p in pairs]
        edges = [(i,ms[0]+j) for i in range(ms[0]) for j in range(ms[1])]
        N, leaf = sum(ms), 0
        for i,s in enumerate(pairs[0][1]+pairs[1][1]):
            for _ in range(s):
                edges.append((i,N+leaf))
                leaf += 1
        assert independent([1]*(N+leaf),edges) == (1+pairs[0][0]+pairs[1][0])*2**leaf
    return 303


def bis_checks():
    count = 0
    ps,ell = (11,13),3
    f = pmul(*ps)
    m,n = 3,2
    for mask in range(1 << (m*n)):
        supports = [tuple(j for j in range(n) if mask >> (i*n+j) & 1) for i in range(m)]
        supports += [(j,) for j in range(n) for _ in range(ell)]
        gens = [1 if S==(0,1) else ps[1-S[0]] if len(S)==1 else 0 for S in supports]
        L = density_by_table(f,gens,[F(1,2)]*len(gens))
        edges = [(i,m+j) for i in range(m) for j in range(n) if j in supports[i]]
        expected = F(independent([1]*m+[1-F(1,2**ell)]*n,edges),2**m)
        assert L[0] == expected
        count += 1
    return count


def units_checks():
    n = 4
    P = (19,25,31,37,41,47) # first three irreducible degree 4, next three degree 5
    assert all(not any(prem(p, g)==0 for g in range(2,1 << ((p.bit_length()-1)//2+1))) for p in P)
    all_E = list(combinations(range(n),2))
    count = 0
    for I in subsets(len(all_E)):
        E = [all_E[i] for i in I]
        gens = []
        for i in range(n):
            a = 1
            for e,p in zip(E,P):
                if i not in e:
                    a = pmul(a,p)
            gens.append(a)
        count_cov = 0
        for A in subsets(n):
            full = all(any(prem(gens[i],p) for i in A) for p in P[:len(E)])
            assert full == all(i in A or j in A for i,j in E)
            count_cov += full
        assert count_cov == independent([1]*n,E)
        count += 1
    return count


if __name__ == "__main__":
    print("PASS polynomial-ring point and demand identities:",ring_checks())
    print("PASS rational-activity greedy and unweighting gadgets:",weights_checks())
    print("PASS fixed-half activation bipartite graph identities:",bis_checks())
    print("PASS unit-point graph cover identities:",units_checks())
