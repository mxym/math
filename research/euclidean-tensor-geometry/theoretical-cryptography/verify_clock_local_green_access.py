#!/usr/bin/env python3
"""Exact checker for clock preconditioning and sparse Ritz witness barriers."""
from fractions import Fraction as F


def eye(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def tr(A):
    return [list(r) for r in zip(*A)]


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def mv(A, x):
    return [dot(r, x) for r in A]


def mm(A, B):
    cols = tr(B)
    return [[dot(r, c) for c in cols] for r in A]


def lin(A, a, B, b):
    return [[a*x+b*y for x, y in zip(r, s)] for r, s in zip(A, B)]


def solve(A, B):
    """Eliminate an SPD A, possibly with several simultaneous RHS columns."""
    n, d = len(A), len(B[0])
    C = [r+s for r, s in zip(A, B)]
    for i in range(n):
        assert C[i][i] > 0
        for j in range(i+1, n):
            if C[j][i]:
                m = C[j][i]/C[i][i]
                for k in range(i, n+d):
                    C[j][k] -= m*C[i][k]
    X = [[F(0)]*d for _ in range(n)]
    for i in reversed(range(n)):
        for j in range(d):
            X[i][j] = (C[i][n+j]-dot(C[i][i+1:n], [x[j] for x in X[i+1:]]))/C[i][i]
    return X


def clock(words, flag):
    T, d = len(words), len(flag)
    D = (T+1)*d
    mu = F(1, 2*T*(T-1))
    A = [[F(0)]*D for _ in range(D)]
    for t in range(T+1):
        for i in range(d):
            A[t*d+i][t*d+i] = F((t>0)+(t<T)) + (
                F(1,T) if t == 0 else mu*flag[i] if t == T else 0)
        if t:
            for i in range(d):
                for j in range(d):
                    A[t*d+i][(t-1)*d+j] = A[(t-1)*d+j][t*d+i] = -words[t-1][i][j]
    return A


def energy(A, x):
    return dot(x, mv(A, x))


def rotation(z):
    c, s = (1-z*z)/(1+z*z), 2*z/(1+z*z)
    return [[c, -s], [s, c]]


def positive(A):
    # A positive square matrix has positive successive elimination pivots.
    assert A == tr(A)
    solve(A, [[F(0)]]*len(A))


T, d = 8, 2
D = (T+1)*d
flag = [0, 1]
words = [rotation(F((-1)**t*(t+1), 3*t+5)) for t in range(T)]
frames = [eye(d)]
for W in words:
    frames.append(mm(W, frames[-1]))
A = clock(words, flag)
mu = F(1, 2*T*(T-1))
f = eye(D)[0]
v = mv(frames[-1], [1, 0])
g = [F(0)]*(T*d) + v
p = v[1]*v[1]
Gf, Gg = tr(solve(A, tr([f, g])))
assert mv(A, Gf) == f and mv(A, Gg) == g
assert Gf[0] == T-p/2
assert Gf[-d:] == [T*v[0], (T-1)*v[1]]
assert dot(f, Gg) == T-p
assert dot(g, Gg) == 2*T-2*p
assert (T-p)**2 > Gf[0]*dot(g,Gg)/8
I = eye(D)
print("exact marked response and relative endpoint correlation")

# Direct elimination of the interior checks the matrix Schur complement.
bd = list(range(d)) + list(range(T*d, D))
md = list(range(d, T*d))
pick = lambda X, r, c: [[X[i][j] for j in c] for i in r]
Q = pick(A, md, bd)
direct = lin(pick(A, bd, bd), 1, mm(tr(Q), solve(pick(A, md, md), Q)), -1)
V = frames[-1]
target = [[F(0)]*(2*d) for _ in range(2*d)]
for i in range(d):
    target[i][i], target[d+i][d+i] = F(2,T), F(1,T)+mu*flag[i]
    for j in range(d):
        target[d+i][j] = target[j][d+i] = -V[i][j]/T
assert direct == target
for z in ([F(1), F(0)], [F(2,3), F(-1,7)]):
    front = mv(tr(V), [t/2 for t in z])
    assert energy(direct, front+z) == dot(z,z)/(2*T)+mu*z[1]*z[1]
print("exact boundary Schur and terminal minimum")

# Evaluate the Chebyshev residual as a matrix polynomial. Independently
# recover the corresponding inverse approximant by solving its linear identity.
X = lin(I, 1, A, -F(1,2))
for r in (0, 1, 2, 4, 8):
    nu = F(16,(r+1)**2)
    Ct0, Ct1 = I, X
    q0, q1 = F(1), 1+nu/2
    for k in range(1, r+1):
        Ct0, Ct1 = Ct1, lin(mm(X, Ct1), 2, Ct0, -1)
        q0, q1 = q1, 2*(1+nu/2)*q1-q0
    R = [[x/q1 for x in row] for row in Ct1]
    positive(lin(I, F(1,2), R, 1))
    positive(lin(I, F(1,2), R, -1))
    M = solve(lin(A, 1, I, nu), lin(I, 1, R, -1))
    positive(M)
    assert all(not M[i][j] for i in range(D) for j in range(D)
               if abs(i//d-j//d) > r)
    Am = mm(A, M)
    lmin = F(1,2*T*(T+1))
    positive(lin(Am, 1, I, -lmin/(2*(lmin+nu))))
    positive(lin(I, F(3,2), Am, -1))
print("relative polynomial preconditioner positivity and exact band widths")

# Append two exactly uniform ancillary dimensions worth of flat bits. The
# terminal vector is v tensor (1,1,1,1)/2, so every component mass is <= 1/4.
out = [amp/2 for amp in v for _ in range(4)]
gt = [amp*(T-int(i//4 == 1)) for i, amp in enumerate(out)]
assert max(x*x for x in out) <= F(1,4)
for ids in ([0], [7], [1,5], [0,1,2]):
    x = [a if i in ids else F(0) for i, a in enumerate(gt)]
    e = [a-b for a,b in zip(gt,x)]
    schur_energy = dot(e,e)/(2*T)+mu*dot(e[4:], e[4:])
    assert schur_energy >= F((T-1)**2,2*T)*(1-F(len(ids),4))

# Verify the identical-magnitude sign pair and swap of slow/fast energies.
minus = clock([[[-x for x in row] for row in W] for W in words], flag)
assert all(abs(a)==abs(b) for ra, rb in zip(A, minus) for a, b in zip(ra, rb))
u = [min(t,T-t) for t in range(T+1)]
slow = [u[t]*frames[t][i][0] for t in range(T+1) for i in range(d)]
fast = [(-1)**(j//d)*z for j, z in enumerate(slow)]
Es, Ef = energy(A, slow), energy(A, fast)
assert Es == sum((u[t]-u[t-1])**2 for t in range(1,T+1))
assert Ef == sum((u[t]+u[t-1])**2 for t in range(1,T+1))
assert energy(minus, fast) == Es and energy(minus, slow) == Ef
assert Ef > Es
print("terminal sparse-witness loss and same-magnitude sign-gauge obstruction")
