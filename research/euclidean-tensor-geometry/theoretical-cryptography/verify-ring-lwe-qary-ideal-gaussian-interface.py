#!/usr/bin/env python3
"""Exact algebra checks for the public HNF/Gram certificate; requires SymPy.

No learning observations, implementations, or target inputs are read.
"""
from fractions import Fraction as F
from functools import cache
from itertools import permutations, product
from math import gcd, lcm, prod
from random import Random

from sympy import Matrix, eye, diag
from sympy.matrices.normalforms import hermite_normal_form


def order(H, i):
    return lcm(*(int(x.q) for x in H.inv()[:, i]))


def span_cost(G, H, S, i):
    d = H.rows
    T = tuple(sorted(S))
    ext = H.row_join(eye(d)[:, list(T)]) if T else H
    Haug = hermite_normal_form(ext)
    o = order(Haug, i)
    if T:
        v = G.extract(list(T), [i])
        d2 = G[i, i] - (v.T * G.extract(list(T), list(T)).inv() * v)[0]
    else:
        d2 = G[i, i]
    assert d2 > 0
    return o, o * o * d2


def gs_diagonal(G):
    G = G.copy()
    ds = []
    for i in range(G.rows):
        ds.append(G[i,i])
        for j in range(i+1,G.rows):
            for k in range(i+1,G.rows):
                G[j,k] -= G[j,i]*G[i,k]/G[i,i]
    return ds


def exact_fixture(G0, H0):
    n = H0.rows
    base_g = lcm(*(order(H0, i) for i in range(n)))
    assert base_g >= 1
    scale = F(7, 97)
    A = [scale * F(x) for x in H0]
    D = lcm(*(a.denominator for a in A))
    g = gcd(*(int(a*D) for a in A))
    primitive = Matrix(n,n,[int(a*D)//g for a in A])
    assert gcd(*(int(x) for x in primitive)) == 1

    @cache
    def c(S,i):
        return span_cost(G0,H0,S,i)
    S = set()
    greedy = []
    for _ in range(n):
        cost, i = min((c(frozenset(S),i)[1],i) for i in range(n) if i not in S)
        S.add(i)
        greedy.append(cost)

    best = None
    cases = 0
    for perm in permutations(range(n)):
        # Independently compute the Hermite normal form in reindexed ambient
        # coordinates and Gram--Schmidt on that actual lattice basis.
        HP = hermite_normal_form(H0[list(perm),:])
        Gp = G0.extract(list(perm),list(perm))
        got = gs_diagonal(HP.T * Gp * HP)
        for k,i in enumerate(perm):
            o,norm2 = c(frozenset(perm[:k]),i)
            assert o == HP[k,k] and base_g % o == 0
            assert norm2 == got[k]
        val = max(got)
        best = val if best is None else min(best,val)
        cases += 1
    assert max(greedy) == best
    return cases


def order_fixtures():
    rng = Random(976053)
    cases = 0
    fixtures = 0
    for d in (2,3,4,5):
        for _ in range(5):
            U = Matrix([[rng.randrange(-4,5) for _ in range(d)] for _ in range(d)])
            G = U.T * U + diag(*(F(j+1,j+3) for j in range(d)))
            H = Matrix([[rng.randrange(-3,5) if i<j else rng.randrange(1,9) if i==j else 0
                         for j in range(d)] for i in range(d)])
            cases += exact_fixture(G,H)
            fixtures += 1
    return fixtures,cases


def gadget_orders():
    count=0
    for d in range(1,9):
        H=eye(d)
        H[0,0]=2**d
        for i in range(1,d):
            H[0,i]=2**d-2**i
        assert lcm(*(order(H,i) for i in range(d))) == 2**d
        S = frozenset()
        for i in reversed(range(d)):
            assert span_cost(eye(d),H,S,i) == (2,4)
            S |= {i}
            count += 1
    return count


def split_exponent():
    A,B=1,0
    count=0
    for j in range(1,18):
        A,B=2*A-B,A+2*B
        H=Matrix([[A,-B],[B,A]])
        assert gcd(A,B) == 1 and H.det() == 5**j
        assert lcm(order(H,0),order(H,1)) == 5**j
        count += 1
    return count


def factor(n):
    ans=[]
    p=2
    while p*p<=n:
        a=0
        while n%p==0:
            n//=p
            a+=1
        if a:
            ans.append((p,a))
        p+=1
    if n>1:
        ans.append((n,1))
    return ans


def trace_checks():
    cases=0
    for M in (1,3,4,5,8,9,12,15,25,35,45,75,105,225,360,385,495):
        fac=factor(M)
        n=prod((p-1)*p**(a-1) for p,a in fac)
        def tr(v):
            ans=1
            for p,a in fac:
                h=p**(a-1)
                if v%(p*h)==0:
                    ans*=h*(p-1)
                elif v%h==0:
                    ans*=-h
                else:
                    return 0
            return ans
        vec={0:F(1)}
        for p,a in fac:
            nxt={}
            for j,c in vec.items():
                for k,b in ((j,c),(j+M//p,-c)):
                    nxt[k]=nxt.get(k,F())+b/F(p**a)
            vec=nxt
        norm=sum(c*d*tr(j-k) for j,c in vec.items() for k,d in vec.items())
        assert norm==F(2**len(fac),M)
        bound=F(n)*norm
        assert bound==prod(F(2*(p-1),p) for p,a in fac)
        if len(fac)<=1:
            assert bound<=2
        cases+=1
    return cases


if __name__ == "__main__":
    print("PASS: exact HNF orders, gadget, split ideal exponents, canonical traces =",
          order_fixtures(), gadget_orders(), split_exponent(), trace_checks())
