#!/usr/bin/env python3
"""Exact quotient-matrix fixture, checked against known local factors."""
from fractions import Fraction as Q
from functools import lru_cache

# x^4 = 4*x^2 - 4 and y^2 = 1.
r = 8
basis = tuple((i, j) for j in range(2) for i in range(4))
index = {pair: k for k, pair in enumerate(basis)}


@lru_cache(None)
def power_x(i):
    if i < 4:
        return tuple(int(j == i) for j in range(4))
    return tuple(4 * a - 4 * b for a, b in zip(power_x(i-2), power_x(i-4)))


def multiplication(element):
    columns = []
    for i, j in basis:
        col = [0] * r
        for a, s, coeff in element:
            for k, value in enumerate(power_x(i+a)):
                col[index[k, (j+s) % 2]] += coeff * value
        columns.append(tuple(col))
    return columns


def transpose(cols):
    return [list(map(Q, row)) for row in zip(*cols)]


def reduce(rows, pivot_limit):
    mat = [list(map(Q, row)) for row in rows]
    pivots = []
    for j in range(pivot_limit):
        i = len(pivots)
        k = next((k for k in range(i, len(mat)) if mat[k][j]), None)
        if k is None:
            continue
        mat[i], mat[k] = mat[k], mat[i]
        value = mat[i][j]
        mat[i] = [a / value for a in mat[i]]
        for k in range(len(mat)):
            if k != i and mat[k][j]:
                value = mat[k][j]
                mat[k] = [a - value*b for a, b in zip(mat[k], mat[i])]
        pivots.append(j)
    return mat, pivots


def prod(A, B):
    cols = tuple(zip(*B))
    return [[sum(a*b for a, b in zip(row, col)) for col in cols] for row in A]


def eye(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def char_poly(M):
    # Faddeev-LeVerrier, high degree first. The expected coefficients below
    # come instead from known polynomials on the local scalar characters.
    n = len(M)
    state = eye(n)
    answer = [Q(1)]
    for k in range(1, n+1):
        state = prod(M, state)
        ck = -sum(state[i][i] for i in range(n)) / k
        answer.append(ck)
        for i in range(n):
            state[i][i] += ck
    assert all(not a for row in state for a in row) or n == 0
    return answer[::-1]


def quotient_poly(theta, constraints):
    identity_cols = list(map(tuple, eye(r)))
    columns = [col for element in constraints for col in multiplication(element)]
    columns.extend(identity_cols)
    _, pivots = reduce(transpose(columns), len(columns))
    assert len(pivots) == r
    start = sum(j < len(columns)-r for j in pivots)
    P = transpose([columns[j] for j in pivots])
    transform, pivots = reduce([a+b for a, b in zip(P, eye(r))], r)
    assert pivots == list(range(r))
    inverse = [row[r:] for row in transform]
    assert prod(inverse, P) == eye(r)
    M = prod(prod(inverse, transpose(multiplication(theta))), P)
    assert all(not a for row in M[start:] for a in row[:start])
    return char_poly([row[start:] for row in M[start:]])


def mul_poly(a, b):
    out = [0] * (len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return out


def divides(h, g):
    a = h[:]
    assert g[-1] == 1
    for top in range(len(a)-1, len(g)-2, -1):
        u = a[top]
        for i in range(len(g)):
            a[top-len(g)+1+i] -= u*g[i]
    return not any(a)


one = [(0, 0, 1)]
theta = [(1, 0, 1), (0, 1, 2)]
minus_one = [(0, 1, 1), (0, 0, -1)]
plus_one = [(0, 1, 1), (0, 0, 1)]
x_sq_minus_two = [(2, 0, 1), (0, 0, -2)]
a, b = [2, -4, 1], [2, 4, 1]
ab = mul_poly(a, b)
cases = [
    ([], mul_poly(ab, ab)),
    ([minus_one], mul_poly(a, a)),
    ([minus_one, x_sq_minus_two], a),
    ([minus_one, plus_one], [1]),
    ([plus_one], mul_poly(b, b)),
    ([plus_one, x_sq_minus_two], b),
    ([one], [1]),
]
for constraints, expected in cases:
    assert quotient_poly(theta, constraints) == expected

# A shifted pair of local values gives a valid base-7 prime digit polynomial,
# whereas the unrelated known fixture prime 11 is not covered.
host = quotient_poly(theta, [plus_one])
G79, G11 = [2, 4, 1], [4, 1]
assert sum(d * 7**i for i, d in enumerate(G79)) == 79
assert sum(d * 7**i for i, d in enumerate(G11)) == 11
for prime in (3, 11, 79):
    assert all(prime % d for d in range(2, prime) if d*d <= prime)
assert divides(host, G79) and not divides(host, G11)
remainder = 3 * 79**2 * 11
exponents = []
for prime in (3, 79):
    e = 0
    while remainder % prime == 0:
        remainder //= prime
        e += 1
    exponents.append(e)
assert exponents == [1, 2] and remainder == 11
print("PASS: 7 exact quotient characteristic polynomials; zero algebra, nilpotent multiplicities, and a radix-cover fixture")
