#!/usr/bin/env python3
"""Exact trace and finite-population checks, independent of the score calculation."""
from fractions import Fraction as F
from itertools import permutations, product
from math import prod


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def tr(a):
    return sum(a[j][j] for j in range(len(a)))


def mm(a, b):
    return [[dot(row, col) for col in zip(*b)] for row in a]


def matrix(k, expr):
    return [[expr(i, j) for j in range(k)] for i in range(k)]


# Rectangular matrix with two nonparallel rank-one class weights and one full class.
m, n, r = 2, 4, 2
W = ([[1, 0], [0, 0]], [[1, 1], [1, 1]],
     [[1, F(-1,2)], [F(-1,2), F(3,2)]], [[1, F(-1,2)], [F(-1,2), F(3,2)]])
D = sum(tr(mm(Q, Q)) for Q in W)/n
panels = 0
for tau in (F(1,3), F(2,5), F(1,2)):
    v = tau*(1-tau)
    R = n*tau
    mean_trace = mean_cross = mean_fourth = 0
    for xs in product((0, 1), repeat=m*n):
        k = sum(xs)
        prob = tau**k*(1-tau)**(m*n-k)
        C = [[xs[i*n+j]-tau for j in range(n)] for i in range(m)]
        G = matrix(m*r, lambda i, k: sum(
            C[i//r][j]*C[k//r][j]*W[j][i%r][k%r] for j in range(n))/R)
        off = [[G[i][r+j] for j in range(r)] for i in range(r)]
        gc = matrix(m*r, lambda i,j:G[i][j]-(1-tau)*(i==j))
        g2 = mm(gc, gc)
        mean_trace += prob*tr(G)
        mean_cross += prob*tr(mm(off, off))
        mean_fourth += prob*tr(mm(g2, g2))
        panels += 1
    assert mean_trace == m*r*(1-tau)
    assert mean_cross == (1-tau)**2*D/n

    # Independent calculation on at most two columns, including ordered pairs.
    col = []
    for V in W:
        pack = []
        for x in product((0,1), repeat=m):
            z = [u-tau for u in x]
            p = tau**sum(x)*(1-tau)**(m-sum(x))
            Y = matrix(m*r, lambda i,k:
                       (z[i//r]*z[k//r]-v*(i//r==k//r))*V[i%r][k%r]/R)
            pack.append((p,Y,mm(Y,Y)))
        col.append(pack)
    expect = sum(p*tr(mm(y2,y2)) for colj in col for p,y,y2 in colj)
    for i in range(n):
        for k in range(i+1,n):
            for p,A,A2 in col[i]:
                for q,B,B2 in col[k]:
                    C = mm(A,B)
                    same, alt = tr(mm(A2,B2)), tr(mm(C,C))
                    assert abs(alt) <= same
                    expect += p*q*(4*same+2*alt)
    assert expect == mean_fourth

# Inclusion-exclusion for 4 distinct draws from a centred population:
# block partitions weighted by the partition-lattice Moebius function.
def parts(seq):
    if not seq:
        yield ()
        return
    first, rest = seq[0], seq[1:]
    for tail in parts(rest):
        yield ((first,),)+tail
        for j in range(len(tail)):
            yield tail[:j] + ((first,)+tail[j],) + tail[j+1:]


from math import factorial
pop = [(2,3),(1,-2),(-3,1),(0,-2),(2,0),(-2,0)]
assert all(sum(a)==0 for a in zip(*pop))
distinct = list(permutations(range(len(pop)),4))
pchecks = 0
for axes in product((0,1), repeat=4):
    brute = sum(prod(pop[j][k] for j,k in zip(row,axes)) for row in distinct)
    expr = 0
    for blocks in parts(tuple(range(4))):
        if any(len(b)==1 for b in blocks):
            continue
        expr += prod((-1)**(len(b)-1)*factorial(len(b)-1)*
                     sum(prod(a[axes[j]] for j in b) for a in pop) for b in blocks)
    assert expr == brute
    pchecks += 1
print("weighted Gram panels / fourth-population enumerations:", panels, pchecks)
