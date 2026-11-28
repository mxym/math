#!/usr/bin/env python3
"""Independent exact reconstruction from moments, plus nonlocal host example."""
from fractions import Fraction as Q
from math import comb, isqrt


def rref(A, pivot_cols):
    a = [list(map(Q, row)) for row in A]
    j = 0
    for c in range(pivot_cols):
        hit = next((i for i in range(j, len(a)) if a[i][c]), None)
        if hit is None:
            continue
        a[hit], a[j] = a[j], a[hit]
        k = a[j][c]
        a[j] = [v/k for v in a[j]]
        for i, row in enumerate(a):
            if i != j and row[c]:
                v = row[c]
                a[i] = [x-v*y for x, y in zip(row, a[j])]
        j += 1
    return j, a


def solve(A, y):
    rank, R = rref([list(a)+[z] for a, z in zip(A, y)], len(A))
    assert rank == len(A)
    return [r[-1] for r in R]


def mul(a, b):
    out = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return out


def reduce_poly(a, c):
    out = list(a)
    assert c[-1] == 1
    d = len(c)-1
    for j in range(len(out)-1, d-1, -1):
        lead = out[j]
        for k in range(d+1):
            out[j-d+k] -= lead*c[k]
    return (out[:d]+[0]*d)[:d]


def newton(c, kmax):
    # Unweighted traces of 1,T,T^2,... on Q[T]/c.
    d = len(c)-1
    z = [d]
    for j in range(1, kmax+1):
        if j <= d:
            z.append(-j*c[d-j]-sum(c[d-i]*z[j-i] for i in range(1, j)))
        else:
            z.append(-sum(c[d-i]*z[j-i] for i in range(1, d+1)))
    return z


def hankel(m, k):
    return [[m[i+j] for j in range(k)] for i in range(k)]


def recover(m, D, real=False):
    if not m[0]:
        return [1], [0]
    if real:
        r, _ = rref(hankel(m, D+1), D+1)
        if r > D:
            return None
    else:
        r = max(k for k in range(1, D+1) if rref(hankel(m, k), k)[0] == k)
    C = solve(hankel(m, r), [-m[r+j] for j in range(r)]) + [Q(1)]
    tr = newton(C, 2*r-2)
    M = solve(hankel(tr, r), m[:r])
    return C, M


def jet(A, B):
    return [sum(comb(j, i)*A[i]*B[j-i] for i in range(j+1)) for j in range(len(A))]


# Independent reference for the branched fixture (without importing its DP).
# At scaling s=2, total feasible values are 3,4, two conjugates with
# T^2-32=0, and two conjugates with (T-1)^2-32=0.
f1, f2 = [12, -7, 1], mul([-32, 0, 1], [-31, -2, 1])
ma, mb = newton(f1, 16), newton(f2, 16)
moments = [a+2*b for a, b in zip(ma, mb)]
c, m = recover(moments, 8, real=True)
assert c == mul(f1, f2)
assert reduce_poly(m, f1) == [1, 0] and reduce_poly(m, f2) == [2, 0, 0, 0]
assert recover(moments[:11], 5, real=True) is None
assert recover([0], 0) == ([1], [0])
assert recover([10], 0, real=True) is None

# Complex test: the leading rank-two minor is zero but rank three is valid.
cubic = [-1, 0, 0, 1]
cube_moments = [6 if j % 3 == 0 else 0 for j in range(7)]
assert rref(hankel(cube_moments, 2), 2)[0] == 1
assert recover(cube_moments, 3) == (cubic, [2, 0, 0])

poly4, poly6 = [97, 176, 86, 16, 1], [937, 744, 206, 24, 1]
knownC = mul(poly4, poly6)
D = 8
rangeK = range(2*D+1)
xjet = [2*2**(j//2) if j % 2 == 0 else 0 for j in rangeK]
yjet = [2*3**(j//2) if j % 2 == 0 else 0 for j in rangeK]
hjet = [(-4)**j + (-6)**j for j in rangeK]
bitpair = [2]+[0]*(2*D)
for n in (0, 1, 2, 3, 8, 32, 65, 128):
    counts = jet(jet(xjet, yjet), hjet)
    for _ in range(n):
        counts = jet(counts, bitpair)
    assert counts == [v*(2**n) for v in newton(knownC, 2*D)]
    c, m = recover(counts, D, real=True)
    assert c == knownC and m == [2**n]+[0]*7
    assert recover(counts[:15], 7, real=True) is None

b = 952
xs = []
for coefficients in (poly4, poly6):
    assert all(0 <= a < b for a in coefficients)
    p = sum(a*b**i for i, a in enumerate(coefficients))
    assert p % 2 and all(p % d for d in range(3, isqrt(p)+1, 2))
    xs.append(p)
assert xs == [835269872737, 842281582057]
assert xs[0]*xs[1] == 703532429853469412680009
print("PASS: eight spectrum panels through 128 cancelling bags, two exact digit primes, unequal weights, complex singular minor and real over-bound detection")
