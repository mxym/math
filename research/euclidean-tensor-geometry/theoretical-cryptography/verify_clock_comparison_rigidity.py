#!/usr/bin/env python3
"""Exact regression checks for FactorClockComparisonRigidity.md, no dependencies."""
from fractions import Fraction as F


def eye(d):
    return [[F(i == j) for j in range(d)] for i in range(d)]


def trans(A):
    return list(map(list, zip(*A)))


def matmul(A, B):
    return [[sum(a * b for a, b in zip(r, c)) for c in zip(*B)] for r in A]


def apply(A, v):
    return [sum(a * b for a, b in zip(r, v)) for r in A]


def modabs(A):
    return [[abs(a) for a in row] for row in A]


def dot(A, B):
    return sum(a * b for a, b in zip(A, B))


def solve(A, b):
    """Independent direct elimination (positive definite test inputs)."""
    A = [list(r) + [c] for r, c in zip(A, b)]
    n = len(b)
    for i in range(n):
        assert A[i][i] > 0
        for j in range(i+1, n):
            if A[j][i]:
                q = A[j][i] / A[i][i]
                for k in range(i, n+1):
                    A[j][k] -= q * A[i][k]
    x = [F(0)]*n
    for i in range(n-1, -1, -1):
        x[i] = (A[i][-1] - dot(A[i][i+1:n], x[i+1:n])) / A[i][i]
    return x


def clock(words, a, tau, flag, absolute=False):
    T, d = len(words), len(flag)
    A = [[F(0)] * ((T+1)*d) for _ in range((T+1)*d)]
    for t in range(T+1):
        for i in range(d):
            A[t*d+i][t*d+i] = F((t>0)+(t<T)) + (a if t == 0 else 0)
            if t == T:
                A[t*d+i][t*d+i] += tau*flag[i]
        if t:
            W = modabs(words[t-1]) if absolute else words[t-1]
            for i in range(d):
                for j in range(d):
                    A[t*d+i][(t-1)*d+j] = A[(t-1)*d+j][t*d+i] = -W[i][j]
    return A


def givens(d, i, j, u):
    R = eye(d)
    c, s = (1-u*u)/(1+u*u), 2*u/(1+u*u)
    R[i][i], R[j][j], R[j][i], R[i][j] = c, c, s, -s
    return R


def signed_permutation(d, seed):
    return [[F(((-1)**((j+seed)//2)) if (j+seed) % d == i else 0)
             for j in range(d)] for i in range(d)]


# First check the scalar Green formula, then solve the full marked clock in a
# nontrivial signed work frame before doing any scalar gauge reduction.
m, T = 3, 9
a, mu = F(1, m), F(1, T-m)
K = clock([eye(1)]*T, a, F(0), [0])
G = [[F(m+min(i, j)) for j in range(T+1)] for i in range(T+1)]
assert matmul(K, G) == eye(T+1)
words = [matmul(givens(4, t%4, (t+1)%4, F(t+2, 2*t+5)),
                 signed_permutation(4, t+1)) for t in range(T)]
flag = [0, 0, 1, 1]
for tau in (F(0), mu, F(3, 2)):
    A = clock(words, a, tau, flag)
    for b in (0, 2):
        e = eye(4)[b]
        psi = e
        for W in words:
            psi = apply(W, psi)
        p = sum(z*z for z, f in zip(psi, flag) if f)
        source = e + [F(0)]*(T*4)
        x = solve(A, source)
        assert apply(A, x) == source
        assert x[b] == m - m*m*tau*p/(1+(m+T)*tau)
print("exact scalar inverse and full marked clock response")

# Exercise positive comparison and greedy rounding for multiple changing
# permutations and signed, nonzero off-permutation entries.
m, T = 8, 64
L, d = T+1, 4
a, mu = F(1, m), F(1, T-m)
scale = F(1, 100*L*(m+T))
words = [matmul(givens(d, t%d, (t+1)%d, (-1)**t*scale),
                 signed_permutation(d, t+2)) for t in range(T)]
flag = [0, 0, 1, 1]
M = clock(words, a, mu, flag, absolute=True)
y = [F(L*m + sum(min(s, t) for s in range(L))) for t in range(L) for i in range(d)]
assert all(q > 0 for q in y)
assert all(z > 0 for z in apply(M, y))  # positive scaling certifies strict DD
assert a+mu < F(1,5)
outcomes = set()
for b, x in enumerate(eye(d)):
    i = b
    for W in words:
        i = max(range(d), key=lambda j: abs(W[j][i]))
        x = apply(W, x)
        assert i == max(range(d), key=lambda j: abs(x[j]))
        assert x[i]*x[i] > F(3,4)
    outcomes.add(flag[i])
assert outcomes == {0, 1}

# Independently realize the endpoint construction from a dense-on-its-plane
# physical word U = R*Pi. Put the evolution into a different internal frame.
j0, j1 = 0, 2
Pi = eye(d)
Pi[j0], Pi[j1] = Pi[j1], Pi[j0]
R = givens(d, j1, j0, scale)
physical = [matmul(R, Pi)] + [eye(d)]*(T-1)
eps = R[j0][j1]**2
assert eps < F(1, 16*L*L*(m+T)**2)
V = physical[0]
QT = eye(d)
Q0 = matmul(matmul(matmul(trans(V), QT), R), Pi)
assert apply(Q0, eye(d)[0]) == eye(d)[0]
frames = [Q0]
for t in range(1, T):
    frames.append(matmul(physical[t-1], frames[-1]))
frames.append(QT)
links = [matmul(matmul(trans(frames[t+1]), physical[t]), frames[t])
         for t in range(T)]
assert links[:-1] == [eye(d)]*(T-1)
assert links[-1] == matmul(R, Pi)
assert all(z > 0 for z in apply(clock(links, a, mu, flag, absolute=True), y))
assert [max(range(d), key=lambda j: abs(links[-1][j][i])) for i in range(d)] == [2,1,0,3]
print("exact diagonal-scaling positivity, greedy rounding, and endpoint-frame construction")

# Exact native 1/4 obstruction: |000> -- H0,H1,Toffoli(0,1;2).
# An algebraic entry is the pair (r,s) representing r+s*sqrt(2).
def qa(x, y):
    return (x[0]+y[0], x[1]+y[1])


def qm(x, y):
    return (x[0]*y[0]+2*x[1]*y[1], x[0]*y[1]+x[1]*y[0])


def H(x, bit):
    h = 1 << bit
    return [qa(qm((0, F(1, 2)), x[i & ~h]),
               qm((0, F(-1 if i&h else 1, 2)), x[i | h]))
            for i in range(len(x))]


u = [(F(i == 0), F(0)) for i in range(8)]
v = H(H(u, 0), 1)
v[3], v[7] = v[7], v[3]
norms = [qm(z, z) for z in v]
p = (0, 0)
for z in norms[4:]:
    p = qa(p, z)
assert p == (F(1, 4), 0)
assert 1+2*p[0]*(1-p[0]) == F(11, 8)
assert a+mu < F(3, 11)  # lower bound for log(11/8) from integrating 1/t
print("exact native p=1/4 and strict all-frame comparison-defect threshold")
