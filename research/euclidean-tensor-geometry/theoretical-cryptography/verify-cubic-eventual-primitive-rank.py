#!/usr/bin/env python3
"""Exact finite checks accompanying cubic-eventual-primitive-rank.md."""
from itertools import combinations, product
from random import Random


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def norm(g, x):
    return sum(x[i] * dot(row, x) for i, row in enumerate(g))


def action(g, x, y):
    return sum(x[i] * dot(row, y) for i, row in enumerate(g))


def rank_witt(n):
    b, r = divmod(n, 8)
    return 4*b + max(0, r-4)


for d in range(1, 513):
    n = d + 4*((d+3)//4)
    assert rank_witt(n-1) == d-1 and rank_witt(n) == d
    n += d == 4
    assert n-d >= 4
    if n == 2*d:
        assert d >= 8 and d % 4 == 0
    else:
        assert n > 2*d and (n % 2 == 1 or n % 8 == 6)

assert not any(sum(xi*xi for xi in x) % 8 == 0
               for x in product(range(4), repeat=4) if any(xi % 2 for xi in x))
qroots = [1, 3, 5, 7]
qidentities = 0
for k in range(3, 17):
    m = 1 << k
    assert len(qroots) == 4 and all((r*r+7) % m == 0 for r in qroots)
    for d in qroots:
        a, b, c = 1, 1, 2
        # Columns are the left products with 1, i, j, k.
        cs = [(a, b, c, d), (-b, a, d, -c),
              (-c, -d, a, b), (-d, c, -b, a)]
        assert all((dot(x, y)+(i == j)) % m == 0
                   for (i,x),(j,y) in product(enumerate(cs), repeat=2))
        qidentities += 1
    qroots = [x for r in qroots for x in (r, r+m)
              if (x*x+7) % (2*m) == 0]


def bdot(x, y):
    return (x & y).bit_count() % 2


def qweight(x):
    assert x.bit_count() % 2 == 0
    return x.bit_count()//2 % 2


w = 255
even = [x for x in range(256) if x.bit_count() % 2 == 0]
assert [x for x in even if not any(bdot(x,y) for y in even)] == [0,w]
assert all(qweight(x ^ y) == (qweight(x) ^ qweight(y) ^ bdot(x,y))
           for x, y in product(even, repeat=2))
assert all(qweight(x) == qweight(x ^ w) for x in even)
span = {0}
for v in (w, 0b11110000, 0b11001100, 0b10101010):
    span |= {x ^ v for x in span}
assert len(span) == 16 and all(qweight(x) == 0 for x in span)


def rep(x):
    return min(x, x ^ w)


quotient = sorted({rep(x) for x in even})
sing = [x for x in quotient if x and qweight(x) == 0]
assert len(quotient) == 64 and len(sing) == 35
planes = {tuple(sorted((x,y,rep(x^y)))) for x, y in combinations(sing,2)
          if bdot(x,y) == 0}
for plane in planes:
    a, b, c = plane
    assert c == rep(a ^ b)
    orth = [x for x in quotient if bdot(x,a) == bdot(x,b) == 0]
    sec = {min(rep(x ^ v) for v in (0,) + plane) for x in orth}
    assert len(orth) == 16 and len(sec) == 4
    assert sum(qweight(x) == 0 for x in sec) == 3
assert len(planes) == 105

a = [[2,1,0,0],[1,2,0,0],[0,0,4,2],[0,0,2,4]]
p4 = [x for x in product(range(4), repeat=4) if any(t % 2 for t in x)]
assert len(p4) == 240
assert {norm(a,x) % 8 for x in p4} == {2,4,6}
assert all(t*norm(a,x) % 8 != 0 for t in (1,3,5,7) for x in p4)
assert norm(a, (0,0,1,0)) == 4

# Exhaust all binary quadratic forms on four variables and their binary
# contractions. Evaluate in bit-mask form, independently of matrix routines.
pairs = list(combinations(range(4),2))
features = [v | sum((1 << k+4) for k,(i,j) in enumerate(pairs)
                    if (v >> i & 1) and (v >> j & 1))
            for v in range(16)]
forms = 0
for a0 in range(1024):
    vals = [(a0 & f).bit_count() for f in features]
    vals2 = [x % 2 for x in vals]
    rad = [x for x in range(16)
           if not any(vals2[x ^ (1 << j)] ^ vals2[x] ^ vals2[1 << j]
                      for j in range(4))]
    any_nonsing_zero = any(x not in rad and vals2[x] == 0
                           for x in range(1,16))
    if any_nonsing_zero:
        continue
    for a1 in range(1024):
        # Outside the radical no residue with even q_0 survived. On the
        # radical, changing the lift of x modulo 4 cannot change its value.
        has_zero = any((vals[x] + 2*(a1 & features[x]).bit_count()) % 4 == 0
                       for x in rad if x)
        if not has_zero:
            assert len(rad) == 4 and all(vals2[x] == (x not in rad) for x in range(16))
        forms += 1
assert forms > 15000


def symmetric(g):
    d = len(g)
    m = [[0]*d for _ in range(d)]
    for i in range(d):
        assert g[i][i] % 2 == 0
        m[i][i] = g[i][i]//2
        for j in range(i+1,d):
            m[i][j] = g[i][j]
    return m


def scalar_graph(g,u):
    z = [row[i] % 2 for i,row in enumerate(g)]
    m = symmetric([[g[i][j]-u*zi*zj for j,zj in enumerate(z)]
                   for i,zi in enumerate(z)])
    return [[int(i == j) for j in range(len(g))]+
            [row[i] for row in m]+[zi] for i,zi in enumerate(z)]


def odd_plane(m):
    if m % 2 == 1:
        return ((m+1)//2,(m-1)//2)
    assert m % 8 == 0
    return (1+m//4,1-m//4)


def hyper_dot(x,y):
    d = (len(x)-1)//2
    return dot(x[:d],y[d:2*d])+dot(y[:d],x[d:2*d])


def last_graph(g):
    d = len(g)-1
    ps = [(g[i][i] % 2,0) for i in range(d)]
    a,b = odd_plane(g[d][d])
    m = symmetric([[g[i][j]-ps[i][0]*ps[j][0] for j in range(d)]
                   for i in range(d)])
    result = [[int(i == j) for j in range(d)]+[row[i] for row in m]+list(ps[i])
              for i in range(d)]
    result.append([0]*d + [g[i][d]-ps[i][0]*a for i in range(d)]+[a,b])
    assert a % 2 or b % 2
    return result


rng = Random(20261128)
graphs = 0
for d in range(1,13):
    for case in range(80):
        g = [[0]*d for _ in range(d)]
        for i in range(d):
            for j in range(i,d):
                g[i][j] = g[j][i] = rng.randint(-37,37)
        u = rng.choice((1,3,5,7))
        cols = scalar_graph(g,u)
        assert all(c[:d] == [int(i == j) for j in range(d)]
                   for i,c in enumerate(cols))
        assert all(g[i][j] == hyper_dot(x,y)+u*x[-1]*y[-1]
                   for (i,x),(j,y) in product(enumerate(cols), repeat=2))
        graphs += 1
        if d == 1:
            continue
        if case % 2 == 0:
            g[-1][-1] = 8*rng.randint(-30,30)
        else:
            g[-1][-1] |= 1
        cols = last_graph(g)
        assert all(g[i][j] == hyper_dot(x[:-1],y[:-1])+x[-2]*y[-2]-x[-1]*y[-1]
                   for (i,x),(j,y) in product(enumerate(cols), repeat=2))
        graphs += 1

print("PASS rank and quaternion", 512, qidentities)
print("PASS quotient planes and obstruction residues", len(planes), len(p4))
print("PASS binary quadratic lifts without a nonsingular zero", forms)
print("PASS integral graph identities", graphs)
