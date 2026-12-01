#!/usr/bin/env python3
"""Exact arithmetic checks for FactorReweightedTrajectoryCertificates.md."""
from fractions import Fraction as F
from itertools import product
from math import comb, factorial, isqrt, log


def mm(A, B):
    return [[sum(A[i][j]*B[j][k] for j in range(2)) for k in range(2)] for i in range(2)]


def add(A, B):
    return [[A[i][j]+B[i][j] for j in range(2)] for i in range(2)]


def scale(A, z):
    return [[x*z for x in row] for row in A]


def tau(A):
    return (A[0][0]+A[1][1])/2


ID = [[F(1), F(0)], [F(0), F(1)]]
X = [[F(0), F(1)], [F(1), F(0)]]
Z = [[F(1), F(0)], [F(0), F(-1)]]


def test_noncommutative_moment():
    # These atoms deliberately do not commute. Verify word-by-word that
    # integrating an index that occurs once gives exact zero.
    atoms = [X, scale(Z, -1), scale(ID, 0)]
    probabilities = [F(1, 2), F(1, 3), F(1, 6)]
    O = scale(ID, 0)
    for A, w in zip(atoms, probabilities):
        O = add(O, scale(A, w))
    values = [add(A, scale(O, -1)) for A in atoms]
    tested = 0
    for s, p in ((2, 2), (3, 2), (3, 3)):
        words = list(product(range(s), repeat=2*p))
        nonsingletons = 0
        for word in words:
            total = F(0)
            for assignment in product(range(len(atoms)), repeat=s):
                mat, w = ID, F(1)
                for a in assignment:
                    w *= probabilities[a]
                for i in word:
                    mat = mm(mat, values[assignment[i]])
                total += w*tau(mat)
            if any(word.count(i) == 1 for i in range(s)):
                assert total == 0
            else:
                nonsingletons += 1
            assert abs(total) <= 2**(2*p)
            tested += 1
        assert nonsingletons <= sum(comb(s, e)*e**(2*p) for e in range(1, min(s,p)+1))
        assert nonsingletons <= p*s**p*p**(2*p)
    for n in range(1, 1001):
        p = n+2
        assert (1 << n)*p < (1 << (4*p))
    print(f"{tested} noncommuting moment-word checks, including singleton cancellation")


def local_coefficients(n):
    t = F(1, 2*n)
    return (1-t*t)/(1+t*t), 2*t/(1+t*t)


def test_exact_layers():
    for n in range(2, 11):
        c, b = local_coefficients(n)
        assert c*c+b*b == 1
        assert F(1, 2*n) <= b <= F(1,n)
        assert c >= 1-F(1, 2*n*n)
        counts = [0]*(n+1)
        weights = []
        for mask in range(1 << n):
            k = mask.bit_count()
            counts[k] += 1
            weights.append(c**(n-k)*b**k)
        assert sum(weights) == (c+b)**n
        assert sum(x*x for x in weights) == 1
        for k in range(n//2+1):
            mass = sum(w for m, w in enumerate(weights) if m.bit_count() == k)
            assert counts[k] == comb(n,k)
            assert mass == comb(n,k)*c**(n-k)*b**k
            assert mass >= F(1,2*4**k*factorial(k))
    print("exact weight, orthogonality and slab bounds, widths 2 through 10")


def test_native_and_sparsity_budgets():
    # This checks the analytic constants without storing the exponential
    # Hilbert space, or forming c**n at exponential test widths.
    for exponent in (64,256,1024,4096):
        n = 1 << exponent
        c, b = local_coefficients(n)
        h = int((exponent*log(2))/(4*log(exponent*log(2))))
        assert 0 < h < n//2
        assert 4**h*factorial(h) <= isqrt(n)
        # Even losing exactly half this layer costs more than 1/n.
        assert F(1,4*4**h*factorial(h)) > F(1,n)
        assert comb(n,h) >= (n//(2*h))**h
        # Coefficient discrepancy after synthesis plus any certified flow.
        assert F(12,100*n)+F(1,(1 << 19)*n) < F(1,n)
        assert c+b <= 1+F(1,n)
    # (1+1/n+4nu)^n <= exp(1+4n nu), 4n nu <=1/100.
    for n in (1,2,4,8,32,128,512):
        nu=F(1,(1 << (n+20))*n*n)
        assert 4*n*nu < F(1,100)
        assert (1 << n)*2*n*nu == F(1,(1<<19)*n)
    # e < 3, exp(x) <= 1/(1-x) for 0 <= x < 1.
    assert 3*3*F(100,99) < 12
    print("inverse-polynomial accuracy, constant native interval gain, and superpolynomial support budgets")


if __name__ == "__main__":
    test_noncommutative_moment()
    test_exact_layers()
    test_native_and_sparsity_budgets()
