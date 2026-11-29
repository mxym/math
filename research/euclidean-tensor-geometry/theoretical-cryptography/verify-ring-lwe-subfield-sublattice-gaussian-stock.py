#!/usr/bin/env python3
"""Finite arithmetic checks for the subfield sublattice Gaussian-stock note.

Only rational probability tables, binomial sums and finite synthetic root
fixtures are tested. No lattice Gaussian sampling is implemented.
"""
from fractions import Fraction as F
from itertools import product
from math import comb, isqrt, prod
from random import Random


def clip_trials():
    checks = strict = 0
    for a, delta, pp, m in product(
        (F(2, 3), F(1), F(21, 20), F(5, 4), F(2), F(5, 2), F(4)),
        (F(1, 8), F(1, 4), F(3, 8)),
        (F(1, 5), F(3, 5), F(1)),
        (1, 2, 7, 12, 25, 48, 256),
    ):
        p = pp * (1 - delta / 2) / max(1, a)
        assert 0 <= p <= 1 and a * p <= 1 - delta / 2
        # Scale all terms to a common exact denominator.
        num, den = p.numerator, p.denominator
        weights = [comb(m, i) * num**i * (den-num)**(m-i) for i in range(m+1)]
        norm = den**m
        assert sum(weights) == norm
        raw = sum(F(i, m)*a*w for i, w in enumerate(weights))
        clipped = sum(min(1, F(i,m)*a)*w for i,w in enumerate(weights))
        assert raw == norm*a*p
        lost = (raw-clipped)/norm
        exact_lost = sum(max(0, F(i,m)*a-1)*w for i,w in enumerate(weights))/norm
        assert lost == exact_lost >= 0
        if a <= 1:
            assert lost == 0
        else:
            tail = sum(w for i,w in enumerate(weights) if a*i > m)/F(norm)
            assert lost <= a*tail
            x = m*delta**2/(2*a*a)
            k = max(32, 2*int(x)+2)
            lower_exp = (1-x/k)**k  # (1-x/k)^k <= exp(-x)
            assert lost <= a*lower_exp
            strict += (lost > 0)
        checks += 1
    assert strict > 0
    return checks, strict


def coset_lifts():
    rng = Random(20261129)
    checked = 0
    for modulus, rank in product((2, 3, 5), (2, 3, 4)):
        all_labels = tuple(product(range(modulus), repeat=rank))
        m = F(1, 16 * rank)
        for _ in range(18):
            # Homogeneous finite subgroup, without special multiplicative weights.
            direction = [rng.randrange(modulus) for _ in range(rank)]
            labels = [v for v in all_labels if sum(t*w for t,w in zip(direction,v))%modulus == 0]
            B = [F(rng.randrange(2,13)) for _ in range(rank)]
            weights = []
            for j in range(rank):
                ww = []
                for c in range(modulus):
                    z = F(1) + m * F(rng.randrange(-5,6),5)
                    t = F(rng.randrange(1,10),10)
                    ww.append((z*t,z*(1-t)))
                weights.append(ww)
            acc = F(0)
            for v in labels:
                Z = [sum(weights[j][c]) for j,c in enumerate(v)]
                p0 = [u/b for u,b in zip(Z,B)]
                A = [b/(1+2*m) for b in B]
                success = prod(a*p for a,p in zip(A,p0))
                assert success >= 1-3*rank*m
                for bits in product((0,1), repeat=rank):
                    output = prod(weights[j][c][b] for j,(c,b) in enumerate(zip(v,bits)))
                    via_lift = success * prod(weights[j][c][b]/Z[j] for j,(c,b) in enumerate(zip(v,bits)))/len(labels)
                    assert via_lift == output / ((1+2*m)**rank*len(labels))
                    acc += via_lift
                    checked += 1
            assert 1 >= acc >= F(13,16)
    return checked


def mod_rank(A, p):
    A = [list(row) for row in A]
    if not A:
        return 0
    d = len(A[0]); k = 0
    for j in range(d):
        i = next((i for i in range(k,len(A)) if A[i][j]%p),None)
        if i is None:
            continue
        A[i],A[k] = A[k],A[i]
        A[k] = [a*pow(A[k][j]%p,-1,p)%p for a in A[k]]
        for i in range(k+1,len(A)):
            t = A[i][j]
            A[i] = [(x-t*y)%p for x,y in zip(A[i],A[k])]
        k += 1
        if k == len(A):
            break
    return k


def splitting():
    rng = Random(477)
    cases = non_split = large_index = 0
    for n,p in ((4,17),(8,17),(16,97),(32,193)):
        assert all(p%j for j in range(2,isqrt(p)+1))
        roots = [x for x in range(1,p) if pow(x,n,p)==p-1]
        assert len(roots)==n
        for d in [1 << j for j in range(n.bit_length())]:
            r = n//d
            image = [pow(x,r,p) for x in roots]
            assert len(set(image))==d
            assert all(image.count(y)==r for y in set(image))
            chosen = [{roots[0]}, set(roots), set()]
            chosen += [{a for a in roots if rng.randrange(4)==0} for _ in range(60)]
            if 1 < d < n:
                fibre = {a for a in roots if pow(a,r,p)==image[0]}
                # tau in this dyadic synthetic fixture maps a to -a.
                E = {a for a in fibre if a < p-a}
                assert len(E)==r//2 and E | {(-x)%p for x in E} == fibre
                assert E.isdisjoint({(-x)%p for x in E})
                joined = E | {pow(x,-1,p) for x in E}
                assert {(-x)%p for x in joined} != joined
                rk = mod_rank([[pow(x,i,p) for i in range(n)] for x in E],p)
                assert rk==r//2 and p**rk == p**(r-rk)
                chosen.append(E)
                large_index += 1
            for E in chosen:
                C = {pow(x,r,p) for x in E}
                closure = {x for x in roots if pow(x,r,p) in C}
                rk_I = mod_rank([[pow(x,i,p) for i in range(n)] for x in E],p)
                rk_J = mod_rank([[pow(x,i,p) for i in range(d)] for x in C],p)
                rk_L = mod_rank([[pow(x,i,p) for i in range(n)] for x in closure],p)
                assert E <= closure
                assert rk_I == len(E) and rk_J == len(C)
                assert rk_L == r*rk_J == len(closure)
                if len(E)==1:
                    assert p**(rk_L-rk_I) == p**(r-1)
                    if r>1:
                        conj = E | {pow(x,-1,p) for x in E}
                        assert len(conj)==2
                        if d>1:
                            assert len({pow(x,r,p) for x in conj})==2
                        cc = {x for x in roots if pow(x,r,p) in {pow(y,r,p) for y in conj}}
                        assert conj < cc
                        non_split += 1
                cases += 1
    return cases, non_split, large_index


def ceil_log2(x):
    a = 0
    while (1 << a) < x:
        a += 1
    return a


def bounds():
    count=0
    for n in range(1,193):
        delta = F(1,16*n)
        for r in range(1,n+1):
            if n%r:
                continue
            d = n//r
            for epsilon in (F(1,2),F(1,35),F(1,2**n)):
                h=ceil_log2(4*n/epsilon)
                L=ceil_log2(4*d/delta)
                assert 4*L <= 8*h
                assert ((1-delta)/(1+2*delta))**r >= 1-3*r*delta >= F(13,16)
                for t in range(-3*r,3*r+1):
                    deficit = ((t+r-1)//r)*r-t
                    assert 0 <= deficit < r
                count+=1
    return count


if __name__ == "__main__":
    print("PASS clipped mass-coin binomial identities:", *clip_trials())
    print("PASS uniform quotient and exact normalized finite output:", coset_lifts())
    print("PASS split-prime base contraction and conjugate obstruction:", *splitting())
    print("PASS smoothing budgets and ramified depth bounds:", bounds())
