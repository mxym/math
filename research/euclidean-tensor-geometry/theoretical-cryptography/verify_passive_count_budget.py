#!/usr/bin/env python3
"""Exact finite checks for FactorPassiveCountBudget.md."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import permutations, product
from math import comb, factorial, lcm, prod


def add(p, q, scale=1):
    out = defaultdict(F, p)
    for a,b in q.items():
        out[a] += scale*b
    return {a:b for a,b in out.items() if b}


def mul(p, q):
    out = defaultdict(F)
    for a,b in p.items():
        for c,d in q.items():
            out[tuple(x+y for x,y in zip(a,c))] += b*d
    return {a:b for a,b in out.items() if b}


def cnorm(p):
    return sum(map(abs,p.values()),F(0))


def direct_fock(U, s, bins):
    dim = len(s)
    ket = {(0,)*dim: F(1)}
    for i,n in enumerate(s):
        dat = {tuple(int(j == k) for k in range(dim)): U[j][i]
               for j in range(dim) if U[j][i]}
        for _ in range(n):
            ket = mul(ket,dat)
    out = defaultdict(F)
    for occ, v in ket.items():
        counts = tuple(sum(occ[i] for i in bank) for bank in bins)
        out[counts] += v*v*prod(factorial(o) for o in occ)/prod(factorial(x) for x in s)
    assert sum(out.values()) == 1
    return out


def grouped_coefficients(U, s, bins):
    dim = len(s)
    q = len(bins)
    zero = (0,)*q
    dims = [tuple(int(i == j) for i in range(q)) for j in range(q)]
    C = [[{dims[j]:sum(U[i][a]*U[i][b] for i in bank)
           for j,bank in enumerate(bins)} for b in range(dim)] for a in range(dim)]
    tally = {}
    for r in product(*(range(x+1) for x in s)):
        chosen = [i for i,m in enumerate(r) for _ in range(m)]
        mat = [C[i] for i in chosen]
        total = {}
        for pm in permutations(chosen):
            term = {zero: F(1)}
            for row,b in zip(mat,pm):
                term = mul(term,row[b])
            total = add(total,term)
        norm = F(prod(comb(a,b) for a,b in zip(s,r)),prod(factorial(x) for x in r))
        tally = add(tally,total,norm)
    return tally


def test_fock():
    U = [[F((-1)**((i & j).bit_count() % 2),2) for j in range(4)] for i in range(4)]
    for s in [(2,1,0,1),(0,2,2,0),(0,0,0,0),(3,0,1,0)]:
        for bins in [[(0,2),(1,)],[(1,),(2,),(3,)],[(0,1,2,3)]]:
            law = direct_fock(U,s,bins)
            out = {}
            for pat,p in law.items():
                for j in product(*(range(x+1) for x in pat)):
                    term = p*prod(comb(x,y) for x,y in zip(pat,j))
                    out = add(out,{j:term})
            assert out == grouped_coefficients(U,s,bins)
            mu = sum(p*sum(pat) for pat,p in law.items())
            for j in range(sum(s)+1):
                assert sum(p*comb(sum(pat),j) for pat,p in law.items() if sum(pat)>=j) <= mu**j
    print("exact repeated-occupation factorial coefficients and physical merged-count bounds")


def test_transfer():
    # A normalized physical one-bin law, 24 photons in one input mode,
    # monitored single-photon probability 1/32 at a splitter.
    n,prob = 24,F(1,32)
    delta, step = F(1,8),F(1,32)
    u = step/delta
    a = [{(j,):F(comb(n,i)*comb(i,j))*(prob*delta)**i*(-1)**(i-j)
          for j in range(i+1)} for i in range(n+1)]
    assert u <= F(1,4)
    # Transfer first D degrees to D/4, and compare with exact rich coefficients.
    for D in [4,8,12,16,20]:
        for k in range(D//4+1):
            base,rich = {},{}
            for i in range(k,n+1):
                fac = comb(i,k)*u**(i-k)
                rich = add(rich,a[i],fac)
                if i <= D:
                    base = add(base,a[i],fac)
            assert cnorm(add(rich,base,-1)) <= F(2)**(1+2*k-D)
            # Independent derivative of the same exact physical polynomial.
            exact = {}
            pref = F(comb(n,k))*(prob*delta)**k
            for i in range(n-k+1):
                middle = F(comb(n-k,i))*(prob*step)**i
                for j in range(i+k+1):
                    exact = add(exact,{(j,):pref*middle*comb(i+k,j)*(-1)**(i+k-j)})
            assert rich == exact
    print("exact coefficient-norm Taylor transfer and physical thinning identity")


def v2(x):
    return (abs(x) & -abs(x)).bit_length()-1


def choose_match(K):
    ns = [2*j for j in range(K+1)]
    lam = [r*(r+1) for r in ns]
    denom = [prod(a-b for i,b in enumerate(lam) if i!=j) for j,a in enumerate(lam)]
    B = 1+max(map(v2,denom))
    r = (1 << B)-1
    p = r*(r+1)
    weights = [F(prod(p-b for i,b in enumerate(lam) if i!=j),D)
               for j,D in enumerate(denom)]
    H = lcm(*(w.denominator for w in weights))
    assert H%2 == 1 and weights[0].numerator%2 == 1
    assert all(w.numerator%2 == 0 for w in weights[1:])
    data = {r:H}
    data.update((n,-int(H*w)) for n,w in zip(ns,weights))
    assert sum(r*c for r,c in data.items())%2 == 1
    for j in range(K+1):
        assert sum(c*(r*(r+1))**j for r,c in data.items()) == 0
    return data


def log_w(r, K):
    lam = r*(r+1)
    co = [F(prod(lam-i*(i+1) for i in range(j)),factorial(j)**2)
          for j in range(K+1)]
    out = [F(0)]*(K+1)
    for j in range(1,K+1):
        out[j] = co[j]-sum((t*out[t]*co[j-t] for t in range(1,j)),F(0))/j
    return out


def test_parity():
    for K in [1,2,3,4,5,8]:
        ds = choose_match(K)
        assert all(sum(c*log_w(r,K)[j] for r,c in ds.items()) == 0
                   for j in range(1,K+1))
    assert choose_match(1) == {3:1,0:1,2:-2}
    def splitter(r):
        out = {(2*i,):F(comb(r,i)**2*factorial(2*i)*factorial(2*r-2*i),
                        (2**(2*r))*factorial(r)**2) for i in range(r+1)}
        assert sum(out.values()) == 1
        return out
    odd = mul({(1,):F(1)},splitter(3))
    even = mul(splitter(2),splitter(2))
    assert all(k[0]%2 == 1 for k in odd) and all(k[0]%2 == 0 for k in even)
    for k in range(4):
        assert sum(p*x[0]**k for x,p in odd.items()) == sum(p*x[0]**k for x,p in even.items())
    print("exact Lagrange/cumulant matches to order 17; explicit parity-disjoint three-moment example")


if __name__ == "__main__":
    test_fock()
    test_transfer()
    test_parity()
