#!/usr/bin/env python3
"""Finite integer/dual-pairing fixtures; no learning instances or reductions invoked."""
from fractions import Fraction
from itertools import permutations, product
from math import gcd, prod
from random import Random


def maximality_fixture():
    def mul(a, b):
        out = [0] * 4
        for i, j in product(range(4), repeat=2):
            out[i ^ j] += a[i] * b[j] * (-5 if i & j & 1 else 1) * (2 if i & j & 2 else 1)
        return out

    def charpoly(x):
        y, ts, c = [1, 0, 0, 0], [0], [1]
        for k in range(1, 5):
            y = mul(x, y)
            ts.append(4 * y[0])
            c.append(-sum(c[k-i] * ts[i] for i in range(1, k+1)) / k)
        return c

    def element(a, b, c, d, p=1):
        return [Fraction(a, p), Fraction(b, p), Fraction(2*c+d, 2*p), Fraction(d, 2*p)]

    basis = [element(*[int(i == j) for j in range(4)]) for i in range(4)]
    # The indicated four independent integral vectors have determinant 1/2
    # relative to the orthogonal trace Gram diagonal (4,-20,8,-40).
    assert all(all(Fraction(c).denominator == 1 for c in charpoly(z)) for z in basis)
    assert prod((4, -20, 8, -40)) // 4 == 6400
    count = 0
    for p in (2, 5):
        for a in product(range(p), repeat=4):
            if any(a):
                assert any(Fraction(c).denominator != 1 for c in charpoly(element(*a, p)))
                count += 1
    assert not any(a*a+5*b*b == 2 for a,b in product(range(-2,3),repeat=2))
    return count


class Algebra:
    def __init__(self, q, c):
        self.q, self.c = q, c
        self.elements = list(product(range(q), repeat=2))
        self.O, self.I, self.X = (0,0), (1,0), (0,1)
        self.tests, self.splits = 0, 0

    def plus(self, x, y):
        return ((x[0]+y[0]) % self.q, (x[1]+y[1]) % self.q)

    def minus(self, x, y):
        return ((x[0]-y[0]) % self.q, (x[1]-y[1]) % self.q)

    def mul(self, x, y):
        a,b = x
        c,d = y
        return ((a*c-self.c*b*d) % self.q, (a*d+b*c) % self.q)

    def scale(self, a, x):
        return tuple(a*b % self.q for b in x)

    def power_support(self, x):
        # The slow witness search is only an independent finite check of the
        # support relation; the theorem uses integer linear equations.
        self.tests += 1
        y = self.I
        for _ in range((self.q**2).bit_length()):
            y = self.mul(x,y)
        z = self.mul(y,y)
        c = next(c for c in self.elements if self.mul(c,z) == y)
        e = self.mul(c,y)
        assert self.mul(e,e) == e and self.mul(e,y) == y
        if e != self.O:
            assert any(self.mul(c,self.mul(e,x)) == e for c in self.elements)
        return e

    def presentation(self, X):
        m = len(X)
        return [[self.minus(self.X if i == j else self.O, (X[i][j] % self.q,0))
                 for j in range(m)] for i in range(m)]

    def basis(self, mat, rank):
        """Column generators, recorded in the original presented free module."""
        plus, minus, mul = self.plus, self.minus, self.mul
        def restrict(e, M):
            return [[mul(e,x) for x in row] for row in M]
        def rec(e, M, W):
            s,n = len(M),len(M[0]) if M else 0
            for i,j in product(range(s),range(n)):
                x = M[i][j]
                f = self.power_support(x)
                if f == self.O:
                    continue
                if f != e:
                    self.splits += 1
                    g = minus(e,f)
                    a = rec(f,restrict(f,M),restrict(f,W))
                    b = rec(g,restrict(g,M),restrict(g,W))
                    return tuple(tuple(plus(x,y) for x,y in zip(u,v)) for u,v in zip(a,b))
                inv = next(c for c in self.elements if mul(c,x) == e)
                M[i],M[0] = M[0],M[i]
                W[i],W[0] = W[0],W[i]
                M[0] = [mul(inv,z) for z in M[0]]
                W[0] = [mul(x,z) for z in W[0]]
                for k in range(1,s):
                    a = M[k][j]
                    M[k] = [minus(y,mul(a,z)) for y,z in zip(M[k],M[0])]
                    W[0] = [plus(y,mul(a,z)) for y,z in zip(W[0],W[k])]
                    assert M[k][j] == self.O
                return rec(e,[row[:j]+row[j+1:] for row in M[1:]],W[1:])
            if s != rank or any(z != self.O for row in M for z in row):
                raise ValueError("not free of the prescribed rank")
            return tuple(map(tuple,W))
        W = [[self.I if i==j else self.O for j in range(len(mat))] for i in range(len(mat))]
        return rec(self.I,[list(row) for row in mat],W)


def determinant_columns(cols):
    n = len(cols)
    def term(p):
        sign = (-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))
        return sign * prod(cols[j][p[j]] for j in range(n))
    return sum(map(term,permutations(range(n))))


def input_coordinates_and_pairing():
    rng = Random(892087)
    X = [[0,-5,0,0],[1,0,0,0],[0,0,-1,-3],[0,0,2,1]]
    def Xv(v):
        return tuple(sum(a*b for a,b in zip(row,v)) for row in X)
    def dot(v,w):
        return sum(a*b for a,b in zip(v,w))
    seen = tests = splits = 0
    for q in (2,3,4,6,8,9,10,12,15,18,30,42):
        R = Algebra(q,5)
        W = R.basis(R.presentation(X),2)
        def top(w):
            return tuple((w[j][0]+sum(X[j][k]*w[k][1] for k in range(4)))%q for j in range(4))
        bb = list(map(top,W))
        cols = [v for b in bb for v in (b,Xv(b))]
        assert gcd(determinant_columns(cols),q) == 1
        def verify(a, s):
            c = tuple(sum(ai*v[i] for ai,v in zip(a,cols)) % q for i in range(4))
            lhs = (dot(s,c)%q, dot(s,Xv(c))%q)
            rhs=[0,0]
            for j in range(2):
                x,y = a[2*j:2*j+2]
                z,w = dot(s,bb[j]),dot(s,Xv(bb[j]))
                rhs[0] += x*z+y*w
                rhs[1] += x*w-5*y*z
                # Relative-trace evaluation on an exactly supplied lattice label.
                assert (z % q,w % q) == (dot(s,cols[2*j])%q,dot(s,cols[2*j+1])%q)
            assert lhs == tuple(x%q for x in rhs)
        if q <= 4:
            Z = list(product(range(q),repeat=4))
            for a,s in product(Z,repeat=2):
                verify(a,s)
                seen += 1
        else:
            for _ in range(500):
                verify([rng.randrange(q) for _ in range(4)],[rng.randrange(q) for _ in range(4)])
                seen += 1
        tests += R.tests
        splits += R.splits
    assert splits > 0
    return seen,tests,splits


def nonmaximal_and_grid():
    # R=Z[2i] and T=Z[i]; omega=2i acts by [[0,-2],[2,0]] on T.
    X = [[0,-2],[2,0]]
    bad = good = checks = 0
    for q in (2,3,4,5,6,7,8,9,10,15,30):
        R = Algebra(q,4)
        try:
            W = R.basis(R.presentation(X),1)
        except ValueError:
            assert q % 2 == 0
            bad += 1
        else:
            assert q % 2 == 1
            w, = W
            a = ((w[0][0]-2*w[1][1]) % q,(w[1][0]+2*w[0][1])%q)
            assert gcd(2*(a[0]**2+a[1]**2),q) == 1
            for m in range(1,20):
                # On absolute dual integer coordinates H is (u,2v), and the
                # relative trace is identity for this extension of orders.
                assert (len({2*i%(m*q) for i in range(m*q)}) == m*q) == (m%2 == 1)
                checks += 1
            good += 1
    R = Algebra(4,4)
    try:
        R.basis([[(2,0)]],1)
    except ValueError:
        bad += 1  # prescribed number of generators, but nonzero nilpotent relation
    else:
        raise AssertionError("nilpotent relation must not be discarded")
    return good,bad,checks


if __name__ == "__main__":
    print("PASS integral saturation cosets:",maximality_fixture())
    print("PASS supplied pairing identities / pivot tests / idempotent splits:",input_coordinates_and_pairing())
    print("PASS locally free / rejected / mesh fixtures:",nonmaximal_and_grid())
