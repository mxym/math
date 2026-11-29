#!/usr/bin/env python3
"""Exact finite fixtures for declared wrapped Gaussian shell formulas.

This checks rational Fourier weights and abstract projection identities only.
It does not generate signals or perform inference on any samples.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from random import Random


def two_power(k):
    return F(1 << k) if k >= 0 else F(1, 1 << -k)


def qf(k, a, H):
    n = len(k)
    return a * sum(x*x for x in k) + 2*sum(
        H[i][j]*k[i]*k[j] for i in range(n) for j in range(i))


def symmetric(n, rng):
    H = [[0]*n for _ in range(n)]
    for i in range(n):
        for j in range(i):
            H[i][j] = H[j][i] = rng.randrange(-2, 3)
    return H


def finite_shells():
    rng = Random(922438)
    checks = tails = 0
    for n in range(2,6):
        points = [(k,sum(i*i for i in k)) for k in product(range(-2,3),repeat=n)]
        low = [(k,s) for k,s in points if s in (1,2)]
        for _ in range(22):
            H,J = symmetric(n,rng),symmetric(n,rng)
            D = [[H[i][j]-J[i][j] for j in range(n)] for i in range(n)]
            a,b = [rng.randrange(-3,4) for _ in (0,1)]
            t = rng.randrange(n*3+4,n*3+9)
            direct = [F(0),F(0),F(0)]
            for k,s in low:
                diff = two_power(-t*s-qf(k,a,H))-two_power(-t*s-qf(k,b,J))
                direct[s] += diff*diff
                checks += 1
            formula1 = 2*n*two_power(-2*t)*(two_power(-a)-two_power(-b))**2
            formula2 = 2*two_power(-4*t)*sum(
                (two_power(-2*a-2*e*H[i][j])-two_power(-2*b-2*e*J[i][j]))**2
                for i in range(n) for j in range(i) for e in (-1,1))
            assert direct[1]==formula1 and direct[2]==formula2

            s = rng.randrange(1,9)
            theta = sum(two_power(-s*k*k) for k in range(-2,3))
            M2 = sum(k*k*two_power(-s*k*k) for k in range(-2,3))
            M4 = sum(k**4*two_power(-s*k*k) for k in range(-2,3))
            direct_off = sum(two_power(-s*l)*qf(k,0,D)**2 for k,l in points if l>2)
            direct_diag = sum(two_power(-s*l)*l*l for _,l in points if l>1)
            formula_off = 4*sum(D[i][j]**2 for i in range(n) for j in range(i))*(
                M2*M2*theta**(n-2)-4*two_power(-2*s))
            formula_diag = n*(M4*theta**(n-1)-2*two_power(-s))+ n*(n-1)*M2*M2*theta**(n-2)
            assert direct_off==formula_off and direct_diag==formula_diag
            tails += 2
    return checks,tails


def normalize_terms(n, pows):
    """Integer arithmetic in Z[X]/(X^n+1), using signed powers."""
    vec=Counter()
    for e in pows:
        z=e%(2*n)
        vec[z%n]+=1 if z<n else -1
    return tuple(vec[i] for i in range(n))


def projectors():
    checks=0
    for n in (2,4,8,16,32):
        z=(0,)*n
        one=(1,)+(0,)*(n-1)
        for j in range(n//2):
            for k in range(n//2):
                qj,qk=2*j+1,2*k+1
                for i in range(n):
                    for h in range(n):
                        lhs=normalize_terms(n,[
                            a*(i-l)*qj+b*(l-h)*qk
                            for l in range(n) for a in (-1,1) for b in (-1,1)])
                        v=normalize_terms(n,[(i-h)*qj,-(i-h)*qj])
                        rhs=tuple(n*u for u in v) if j==k else z
                        assert lhs==rhs
                        checks+=1
            assert normalize_terms(n,[0,0])==tuple(2*v for v in one)
        for i in range(n):
            for h in range(n):
                lhs=normalize_terms(n,[
                    a*(i-h)*(2*j+1)
                    for j in range(n//2) for a in (-1,1)])
                assert lhs==(tuple(n*v for v in one) if i==h else z)
    return checks


def contraction():
    checks=0
    for c in (F(1,8), F(1,4), F(3,8)):
        assert 6*c*c+2*c**3<=2 and c**4+2*c**3<=1
        for a,l in product((F(7,8),0,F(3)), (F(5,9),0,F(4,7))):
            assert a**4+(6*c*c+2*c**3)*a*a*l*l+(c**4+2*c**3)*l**4<=(a*a+l*l)**2
            checks+=1
    return checks


if __name__ == "__main__":
    print("PASS signed low shells and signed radial tails:",*finite_shells())
    print("PASS exact dyadic Fourier projectors:",projectors())
    print("PASS scalar heat contraction polynomial:",contraction())
