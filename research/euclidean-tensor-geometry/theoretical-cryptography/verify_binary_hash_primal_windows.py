#!/usr/bin/env python3
"""Exact finite checks for binary-hash-primal-windows.md, standard library."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb, log
import random


def basis_rank(items):
    basis = {}
    for v in items:
        while v:
            bit = v.bit_length()
            if bit in basis:
                v ^= basis[bit]
            else:
                basis[bit] = v
                break
    return len(basis)


def pair(x,y):
    return (x & y).bit_count() & 1


def affine_rank_checks():
    rng = random.Random(91743)
    row_checks = 0
    moment_checks = 0
    pair_checks = 0
    for n in (2,3,4,5,7):
        for ell in (1,2):
            D = n+ell
            family = [x | (1<<(n+i)) for x in range(1<<n)
                      if x.bit_count() <= min(2,n) for i in range(ell)]
            for x,y in combinations(family,2):
                assert basis_rank([x,y]) == 2
                pair_checks += 1
            for _ in range(120):
                vs = rng.sample(family,rng.randrange(1,min(7,len(family))+1))
                rank = basis_rank(vs)
                nr = sum(all(pair(x,v)==0 for v in vs) for x in range(1<<D))
                assert nr == 1<<(D-rank)
                row_checks += 1
                powers = [rng.randrange(1,4) for _ in vs]
                k = 1 if D >= 7 else rng.randrange(1,3)
                q = Fraction(1,1<<k)
                poly = [( (-q)**a, (1-q)**a-(-q)**a ) for a in powers]
                exact = Fraction(0)
                for sel in range(1<<len(vs)):
                    coef = Fraction(1)
                    sub = []
                    for i,(v,(c0,c1)) in enumerate(zip(vs,poly)):
                        if (sel>>i)&1:
                            coef *= c1
                            sub.append(v)
                        else:
                            coef *= c0
                    exact += coef*q**basis_rank(sub)
                # Direct row pattern count first, then k independent rows.
                mask = Counter()
                for x in range(1<<D):
                    mask[sum((pair(x,v)==0)<<i for i,v in enumerate(vs))] += 1
                if k==2:
                    conv = Counter()
                    for a,num_a in mask.items():
                        for b,num_b in mask.items():
                            conv[a&b] += num_a*num_b
                    mask = conv
                total = Fraction(0)
                for s,num in mask.items():
                    val = Fraction(num,1<<(D*k))
                    for i,a in enumerate(powers):
                        val *= (((s>>i)&1)-q)**a
                    total += val
                assert exact == total and abs(total) <= 2**len(vs)*q**rank
                if rank == len(vs):
                    indep = Fraction(1)
                    for a in powers:
                        indep *= q*(1-q)**a + (1-q)*(-q)**a
                    assert total == indep
                moment_checks += 1
    return row_checks,moment_checks,pair_checks


def likelihood_checks():
    rng = random.Random(310081)
    point_checks = 0
    truncation_checks = 0
    tilt_checks = 0
    for n in range(5,12):
        for k in (2,3,4):
            M = 1<<k
            cs = [comb(n,w) for w in range(n+1)]
            hits = [i for i,c in enumerate(cs) if c >= M]
            if not hits:
                continue
            u = min(hits)
            for p in (Fraction(1,7),Fraction(1,4),Fraction(3,8)):
                b = p/(1-p)
                ps = [p**w*(1-p)**(n-w) for w in range(n+1)]
                cp = M*ps[u]
                qp = b*b/(1+b*b)
                v = sum(Fraction(cs[w], M)*b**(2*(w-u)) for w in range(u,n+1))
                bin_tail = sum(cs[w]*qp**w*(1-qp)**(n-w) for w in range(u,n+1))
                assert cp*cp*v == M*(p*p+(1-p)**2)**n*bin_tail
                tilt_checks += 1
                for _ in range(4):
                    rows = [rng.randrange(1<<n) for _ in range(k)]
                    Ns = [[0]*(n+1) for _ in range(M)]
                    for x in range(1<<n):
                        y = sum(pair(r,x)<<i for i,r in enumerate(rows))
                        Ns[y][x.bit_count()] += 1
                    for w in range(n+1):
                        assert sum(ns[w] for ns in Ns) == cs[w]
                    for y in range(M):
                        direct = M*sum(Ns[y][w]*ps[w] for w in range(n+1))
                        centered = sum(b**(w-u)*(Ns[y][w]-Fraction(cs[w],M))
                                       for w in range(n+1))
                        assert direct-1 == cp*centered
                        point_checks += 1
                    for J in range(1,u+2):
                        W = sum(cs[w]*ps[w] for w in range(u-J))
                        Qs = [M*sum(ns[w]*ps[w] for w in range(u-J)) for ns in Ns]
                        pe = sum(q != 0 for q in Qs)
                        lhs = sum(abs(q-W) for q in Qs)/(2*M)
                        assert (1-Fraction(pe,M))*W <= lhs <= W
                        assert lhs == W-sum(min(q,W) for q in Qs)/M
                        truncation_checks += 1
    return point_checks,truncation_checks,tilt_checks


def rate_separation_checks():
    for a in range(1,1000):
        b = Fraction(a,1000)
        x = (1-b*b)/(1+b*b)
        y = 2*b/(1+b*b)
        assert x*x+y*y==1
        # For 0<z<1 the j=2 term alone makes d(z)<z^2 d(1).
        assert x*x-x**4+y*y-y**4 > 0
        p=float(b/(1+b))
        q=float(b*b/(1+b*b))
        d=float((1-2*b/(1+b))**2/(1+(1-2*b/(1+b))**2))
        def H(t):
            return -(t*log(t)+(1-t)*log(1-t))/log(2)
        assert H(p)>H(q)>1-H(d)
    return 999


if __name__ == "__main__":
    print("PASS: affine ranks, centered moments, distinct pairs =", affine_rank_checks())
    print("PASS: exact likelihoods, low-tail truncations, tilt identities =", likelihood_checks())
    print("PASS: boundary separation identities =", rate_separation_checks())
