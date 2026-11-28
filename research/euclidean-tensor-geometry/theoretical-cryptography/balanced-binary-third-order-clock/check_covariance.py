#!/usr/bin/env python3
"""Exact sign moments, rank/cube second-moment inputs, and trace identities."""
from fractions import Fraction as F
from itertools import combinations, product


def dot(u, v):
    return sum(a*b for a, b in zip(u, v))


def tr(mat):
    return sum(row[i] for i, row in enumerate(mat))


def mm(a, b):
    return [[dot(r, c) for c in zip(*b)] for r in a]


def gm(rows, cols, tau):
    return [[dot(r, s)/(cols*tau) for s in rows] for r in rows]


panels = 0
for n in range(4, 15, 2):
    qs = [i-F(n-1, 2) for i in range(n)]
    mean2 = mean4 = me = 0
    panels_n = 0
    for inc in combinations(range(n), n//2):
        s = [-1] * n
        for j in inc:
            s[j] = 1
        mean2 += s[0]*s[1]
        mean4 += s[0]*s[1]*s[2]*s[3]
        me += F((n-1), n)*dot(s, qs)**2/dot(qs, qs)
        panels_n += 1
    assert F(mean2, panels_n) == F(-1, n-1)
    assert F(mean4, panels_n) == F(3, (n-1)*(n-3))
    assert me/panels_n == 1
    panels += panels_n

def comb2(k):
    return k*(k-1)//2


rows = cols = 3
states = 0
for tau in (F(1, 2), F(1, 3), F(1, 5)):
    v = tau*(1-tau)
    rho4 = tau*(1-tau)**4+(1-tau)*tau**4
    mean = [F(0)]*5
    for flat in product((0, 1), repeat=rows*cols):
        k = sum(flat)
        p = tau**k*(1-tau)**(rows*cols-k)
        c = [[a-tau for a in flat[i*cols:(i+1)*cols]] for i in range(rows)]
        g = gm(c, cols, tau)
        gc = [[g[i][j]-(1-tau)*(i==j) for j in range(rows)] for i in range(rows)]
        g2 = mm(gc, gc)
        mean[0] += p*tr(g)
        mean[1] += p*g[0][1]**2
        mean[2] += p*g[0][1]**4
        mean[3] += p*g[0][1]**2*g[0][2]**2
        mean[4] += p*tr(mm(g2, g2))
        states += 1
    r = cols*tau
    assert mean[0] == rows*(1-tau)
    assert mean[1] == cols*v**2/r**2
    assert mean[2] == (cols*rho4**2+3*cols*(cols-1)*v**4)/r**4
    assert mean[3]-mean[1]**2 == v**2*cols*(rho4-v**2)/r**4

    ys = []
    for c in product((0, 1), repeat=rows):
        k = sum(c)
        p = tau**k*(1-tau)**(rows-k)
        cc = [a-tau for a in c]
        y = [[(a*b-v*(i==j))/r for j, b in enumerate(cc)] for i, a in enumerate(cc)]
        ys.append((p, y, mm(y, y)))
    single = sum(p*tr(mm(z, z)) for p, y, z in ys)
    ss = abs_mix = 0
    for p, y, z in ys:
        for pp, yy, zz in ys:
            zy = tr(mm(z, zz))
            v2 = mm(y, yy)
            alt = tr(mm(v2, v2))
            assert abs(alt) <= zy
            ss += p*pp*zy
            abs_mix += p*pp*alt
    assert mean[4] == cols*single+comb2(cols)*(4*ss+2*abs_mix)
    assert mean[4] <= cols*single+6*comb2(cols)*ss
print("balanced-sign samples / Bernoulli panels / parameters:", panels, states, 3)
