#!/usr/bin/env python3
"""Independent rational matrix controls for the cyclic/converse constructions."""
from fractions import Fraction as F
from math import comb


def matmul(A, B):
    return tuple(tuple(sum(x*y for x, y in zip(a, b)) for b in zip(*B)) for a in A)


def col(A, j):
    return tuple(a[j] for a in A)


def advance(A, x):
    return tuple(sum(u*v for u, v in zip(row, x)) for row in A)


def rank(rows):
    rows = [[F(x) for x in a] for a in rows]
    r = 0
    for j in range(len(rows[0])):
        i = next((i for i in range(r, len(rows)) if rows[i][j]), None)
        if i is None:
            continue
        rows[r], rows[i] = rows[i], rows[r]
        rows[r] = [v/rows[r][j] for v in rows[r]]
        for i in range(r+1, len(rows)):
            t = rows[i][j]
            if t:
                rows[i] = [x-t*y for x, y in zip(rows[i], rows[r])]
        r += 1
    return r


def mul(D, x, y):
    a, b = x
    c, d = y
    return (a*c+D*b*d, a*d+b*c)


def inv(D, x):
    a, b = x
    n = a*a-D*b*b
    return (a/n, -b/n)


def power(D, x, n):
    if n < 0:
        return power(D, inv(D, x), -n)
    ans = (F(1), F(0))
    while n:
        if n & 1:
            ans = mul(D, ans, x)
        x = mul(D, x, x)
        n //= 2
    return ans


def representation(D, x):
    a, b = x
    return ((a, D*b), (b, a))


exponents = tuple(range(-4, 5))
quadratics = 0
for D, r in ((2, 2), (5, 3), (-1, 2)):
    alpha = mul(D, (F(r), F(1)), inv(D, (F(r), F(-1))))
    assert mul(D, alpha, (alpha[0], -alpha[1])) == (1, 0)
    blocks = {e: representation(D, power(D, alpha, e)) for e in exponents}
    state = {e: (1, 0) for e in exponents}
    a = {e: (F(2*abs(e)+1, 3+abs(e)), F(e, 7)) for e in exponents}
    seen = set()
    for n in range(26):
        z = power(D, alpha, n)
        assert z not in seen
        seen.add(z)
        for e in exponents:
            assert state[e] == power(D, z, e)
        evaluated = [mul(D, a[e], power(D, z, e)) for e in exponents]
        assert sum(x[1] for x in evaluated) == 0
        # A rational trace half evaluated directly from linear block coordinates.
        value = sum(a[e][0]*state[e][0]+D*a[e][1]*state[e][1] for e in exponents)
        assert value == sum(x[0] for x in evaluated)
        state = {e: advance(blocks[e], state[e]) for e in exponents}
        quadratics += len(exponents)
print("norm-one quadratic updates:", quadratics,
      "rational readouts:", 3*26, "distinct parameters per field:", 26)

# Actual word-product block embedding with one output matrix column.
P = tuple(tuple(comb(i, j) if j <= i else 0 for j in range(4)) for i in range(4))
exps = (-2, 1, 0)
D = tuple(tuple(F(2)**e if i == j else 0 for j in range(3))
          for i, e in enumerate(exps))
nvars = 9


def gate(block, offset):
    return tuple(tuple(block[i-offset][j-offset]
                       if offset <= i < offset+len(block) and offset <= j < offset+len(block)
                       else int(i == j)
                       for j in range(nvars)) for i in range(nvars))


def seed(v):
    return tuple(tuple(x if j == nvars-1 else 0 for j in range(nvars)) for x in v)


def read(word_matrix):
    x = col(word_matrix, nvars-1)
    # A cusp, a split torus, and a rational constant in a third block.
    return (x[2]+x[4]+3*x[7], x[3]+x[5]+5*x[7], x[6]+2*x[7])


U1, U2 = gate(P, 0), gate(D, 4)
B1 = seed((1, 0, 0, 0, 0, 0, 0, 0, 0))
B2 = seed((0, 0, 0, 0, 1, 1, 1, 0, 0))
B3 = seed((0, 0, 0, 0, 0, 0, 0, 1, 0))
assert read(B3) == (3, 5, 2)
for n in range(39):
    assert read(B1) == (n*n, n*n*n, 0)
    assert read(B2) == (F(2)**(-2*n), 2**n, 1)
    B1, B2 = matmul(U1, B1), matmul(U2, B2)
print("common word-matrix readout:", 2*39+1, "case blocks:", 3)

# Semisimple sign, non-torsion scale and unipotent time stay independent.
# After imposing sign^2=1, the displayed bounded monomial panel has full rank.
basis = [(a, b, c) for a in range(2) for b in range(4) for c in range(4)]
for shift in (0, 1, 7):
    panel = [[(-1)**(n*a)*2**(n*b)*n**c for a, b, c in basis]
             for n in range(shift, shift+len(basis))]
    assert rank(panel) == len(basis)
print("cyclic sign/scale/time bounded rank:", len(basis), "shifts:", 3)
