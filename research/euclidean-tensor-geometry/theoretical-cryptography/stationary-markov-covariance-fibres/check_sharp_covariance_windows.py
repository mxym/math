#!/usr/bin/env python3
"""Exact rational checks of the lag index, signs, and continuous ambiguity."""
from itertools import product
from random import Random
from sympy import Matrix, eye, ones, zeros


def frame(d):
    return [Matrix([1 if j < i else -i if j == i else 0 for j in range(d)])
            for i in range(1, d)]


def skew(u, v):
    return u*v.T - v*u.T


def edge(u, v):
    return u*v.T + v*u.T


def sym(X):
    return (X + X.T)/2


def covariances(M, last):
    """Normalized coordinates, uniform pi. Include horizon zero."""
    d = M.rows
    H = eye(d) - ones(d)/d
    out = [zeros(d), H]
    L = H
    for n in range(2, last+1):
        L = L*M
        out.append(2*out[-1] - out[-2] + L + L.T)
    return out


def split_change(M, N):
    assert M*ones(M.rows, 1) == ones(M.rows, 1)
    assert N.T*ones(N.rows, 1) == ones(N.rows, 1)
    assert min(M) > 0 and min(N) > 0


sharp = terms = checks = 0
for v, r in product((4, 6), range(5)):
    d = 1 + v + r
    h = frame(d)
    a = [skew(h[i], h[i+1]) for i in range(0, v, 2)]
    A = sum(a, zeros(d))/(100*d*d*d)
    B = A - 2*a[1]/(100*d*d*d)
    path = [h[0], *h[v:], h[2]]
    E = sum((edge(u, w) for u, w in zip(path, path[1:])), zeros(d))
    S = ones(d)/d + E/(100*d*d*d)
    M, N = S+A, S+B
    split_change(M, N)
    assert A.rank() == B.rank() == v
    cm, cn = (covariances(X, r+4) for X in (M, N))
    assert cm[:r+4] == cn[:r+4] and cm[-1] != cn[-1]
    sharp += 1
    terms += len(cm)
    for j in range(r+2):
        assert (A*S**j*A == B*S**j*B) == (j <= r)
        checks += 1
print("Sharp positive kernels / count windows / first transfer-difference checks:", sharp, terms, checks)


rng = Random(484)
panels = tested = formulas = 0
for trial in range(12):
    d = 6
    h = frame(d)
    a = [skew(h[i], h[i+1]) for i in (0, 2)]
    small = 100*d*d*d
    E = sum((rng.choice((0, 0, 0, 1, -1))*edge(h[i], h[j])
             for i in range(d-1) for j in range(i+1, d-1)), zeros(d))
    S = ones(d)/d + E/small
    A = sum(a, zeros(d))/small
    V = sum((u*u.T/(u.dot(u)) for u in h[:4]), zeros(d))
    W = eye(d)-ones(d)/d-V
    D, X, L = V*S*V, V*S*W, W*S*W
    H = [V, D]
    for k in range(2, 6):
        H.append(D*H[k-1] + sum((X*L**j*X.T*H[k-j-2] for j in range(k-1)), zeros(d)))
    for k, hk in enumerate(H):
        assert V*S**k*V == hk
        formulas += 1
    cm = covariances(S+A, 9)
    for signs in product((-1, 1), repeat=2):
        B = sum((s*Ai for s, Ai in zip(signs, a)), zeros(d))/small
        # Map the two signs to two consecutive vectors each.
        U = sum((signs[i//2]*u*u.T/u.dot(u) for i,u in enumerate(h[:4])), zeros(d))
        assert A*U == B
        split_change(S+A, S+B)
        eq = (U*D == D*U and U*X*X.T == X*X.T*U)
        cn = covariances(S+B, 9)
        assert (cm == cn) == (cm[:6] == cn[:6]) == eq
        panels += 1
        tested += len(cm)
print("Orthogonal-slice panels / tested count pairs / Schur-series coefficients:", panels, tested, formulas)

d=8
g=[Matrix([1 if j==i else -1 if j==i+1 else 0 for j in range(d)]) for i in (0,2,4,6)]
proj=sum((u*u.T/2 for u in g),zeros(d))
S=ones(d)/d
a=(skew(g[0],g[1])+skew(g[2],g[3]))/100
ar=[]
for t in range(9):
    from sympy import Rational
    x,y=Rational(1-t*t,1+t*t),Rational(2*t,1+t*t)
    u=x*g[0]+y*g[2]
    v=-y*g[0]+x*g[2]
    b=(skew(u,g[1])+skew(v,g[3]))/100
    assert b*b == -proj/2500
    split_change(S+a,S+b)
    assert covariances(S+a, 7) == covariances(S+b, 7)
    ar.append(tuple(b))
assert len(set(ar))==9
p=S
aa=skew(g[0],g[1])/100
assert covariances(p+aa,2)==covariances(p+2*aa,2)
assert covariances(p+aa,3)!=covariances(p+2*aa,3)
print("Distinct rational continuous-fibre samples / rank-two sharp controls:", len(ar), 1)
