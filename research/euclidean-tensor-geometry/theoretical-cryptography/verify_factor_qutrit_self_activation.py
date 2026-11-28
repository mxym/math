#!/usr/bin/env python3
"""Exact Gaussian-integer checks for the qutrit two-use code and Kraus realization."""

from itertools import product


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def add(z, w):
    return z[0] + w[0], z[1] + w[1]


def mul(z, w):
    return z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0]


def conj(z):
    return z[0], -z[1]


def scl(c, z):
    return c*z[0], c*z[1]


def zsum(xs):
    a = (0, 0)
    for x in xs:
        a = add(a, x)
    return a


I = [[1,0,0],[0,1,0],[0,0,1]]
J = [[0,1,0],[1,0,0],[0,0,0]]
H = [[0,0,0],[0,1,1],[0,1,-1]]
# U = B/7, with B=4J+i(4H-I). The squared bottom-row
# scale of V_1, after multiplication by 49, is the integer 8.
B = [[(4*J[i][j],4*H[i][j]-I[i][j]) for j in range(3)] for i in range(3)]
v = [(2,0),(0,1),(0,1)]
for i,j in product(range(3), repeat=2):
    gram = zsum(mul(conj(B[k][i]),B[k][j]) for k in range(3))
    corrected = add(gram,scl(8,mul(v[i],conj(v[j]))))
    require(corrected==(49*I[i][j],0), ("isometry Gram",i,j,corrected))

# For the rank-two code use basis vectors of squared norms 1 and 2,
# so equality of the normalized diagonal terms avoids square roots.
u = ((0,0),)
w = ((1,2),(2,1))
for X,Y in product((I,J,H), repeat=2):
    def c(x,y):
        return sum(X[a][c]*Y[b][d] for a,b in x for c,d in y)
    require(c(u,w)==c(w,u)==0, ("off diagonal",X,Y))
    require(c(w,w)==2*c(u,u), ("diagonal",X,Y))

print("PASS: nine exact Gaussian-integer isometry Gram entries and nine code basis products")
