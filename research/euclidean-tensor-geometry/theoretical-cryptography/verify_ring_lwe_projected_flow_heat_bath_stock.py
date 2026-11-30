"""Finite checks for projected-flow-heat-bath-stock; needs Python 3 and mpmath.

Tests only fixed synthetic graphs and supplied forward quantities. It is not
an implementation of the sampler or of an inference procedure.
"""
from fractions import Fraction as F
from itertools import product
import math
import mpmath as mp

mp.mp.dps = 60


def tr(a):
    return list(map(list, zip(*a)))


def mm(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in tr(b)] for row in a]


def diag(xs):
    return [[v if i == j else F(0) for j in range(len(xs))]
            for i, v in enumerate(xs)]


def inverse_det(a):
    n = len(a)
    d = F(1)
    q = [list(map(F, row))+ident for row, ident in zip(a, diag([F(1)]*n))]
    for i in range(n):
        j = next(j for j in range(i, n) if q[j][i])
        if j != i:
            q[i], q[j] = q[j], q[i]
            d = -d
        v = q[i][i]
        d *= v
        q[i] = [x/v for x in q[i]]
        for j in range(n):
            if j != i:
                v = q[j][i]
                q[j] = [a-v*b for a, b in zip(q[j], q[i])]
    return [row[n:] for row in q], d


def cut_and_cycles(n, edges):
    roots = list(range(n))

    def root(i):
        while roots[i] != i:
            i = roots[i]
        return i

    tree, free = [], []
    for j, (u, v) in enumerate(edges):
        x, y = root(u), root(v)
        if x == y:
            free.append(j)
        else:
            roots[x] = y
            tree.append(j)
    keep = [i for i in range(n) if root(i) != i]
    d = [[F((u == i)-(v == i)) for i in keep] for u, v in edges]
    f = [[F(i == j) for j in free] for i in range(len(edges))]
    # Integral lift matrix from rooted vertex potentials and free edge values.
    assert abs(inverse_det([a+b for a, b in zip(d, f)])[1]) == 1
    return d, f, keep, tree, free


def data(n, edges, heat):
    d, f, keep, _, free = cut_and_cycles(n, edges)
    q = diag(heat)
    h = mm(mm(tr(d), q), d)
    hi, det = inverse_det(h)
    p = mm(mm(d, hi), mm(tr(d), q))
    k = [[F(i == j)-p[i][j] for j in range(len(p))] for i in range(len(p))]
    assert mm(k, k) == k
    assert not any(any(row) for row in mm(k, d))
    assert mm(tr(k), q) == mm(q, k)
    s = mm(mm(tr(f), q), mm(k, f))
    assert inverse_det(s)[1]*det == math.prod(heat)
    return d, f, keep, free, q, k, s, det


def mpf(q):
    return mp.mpf(q.numerator)/q.denominator


def circ(a, x, K=12):
    return 1+2*sum(a**(k*k)*mp.cos(2*mp.pi*k*x) for k in range(1, K+1))


def check_integral():
    known = [
        (2, [(0, 1), (0, 1), (0, 1)]),
        (4, [(0, 2), (0, 3), (1, 2), (1, 3)]),
        (5, list(product(range(2), range(2, 5)))),
        (6, [(0, 3), (0, 4), (1, 4), (1, 5), (2, 5), (2, 3)]),
        (6, [(0, 1), (0, 1), (2, 3), (2, 3), (4, 5)]),
    ]
    checks = 0
    for n, edges in known:
        m = len(edges)
        for salt in range(2):
            heat = [F(8+(3*i+salt) % 5, 8) for i in range(m)]
            cs = [F(((4*i+salt) % 13)-6, 11) for i in range(m)]
            d,f,keep,free,q,k,s,det = data(n, edges, heat)
            # The normalized projected quadratic is checked in the independent
            # free-edge basis, factoring out the exact known shift first.
            v = [sum(x*y for x,y in zip(row,cs)) for row in k]
            qv = [te*x for te,x in zip(heat,v)]
            h = [mpf(qv[j]) for j in free]
            cst = mpf(sum(te*x*x for te,x in zip(heat,v)))
            ss = [list(map(mpf, row)) for row in s]
            rank = len(free)
            z = mp.mpf(0)
            for ys in product(range(-25, 26), repeat=rank):
                e = sum(ys[i]*ss[i][j]*ys[j] for i in range(rank) for j in range(rank))
                e -= 2*sum(x*y for x,y in zip(h,ys))
                z += mp.exp(-(cst+e))
            # Direct quadrature on the vertex torus, with independent scalar
            # Fourier heat values and all nonroot angles included.
            grid = 12
            an = [mp.exp(-mp.pi**2/mpf(t)) for t in heat]
            table = [[circ(a, mpf(c)+mp.mpf(j)/grid) for j in range(grid)]
                     for a,c in zip(an,cs)]
            locations = {vert:j for j,vert in enumerate(keep)}
            integral = mp.mpf(0)
            for angles in product(range(grid), repeat=len(keep)):
                theta = [angles[locations[j]] if j in locations else 0
                         for j in range(n)]
                integral += math.prod(vals[(theta[u0]-theta[u1]) % grid]
                                      for vals,(u0,u1) in zip(table,edges))
            integral /= grid**len(keep)
            expected_z = mp.pi**(mp.mpf(rank)/2)*mp.sqrt(mpf(det/math.prod(heat)))*integral
            assert abs(z/expected_z-1) < mp.mpf('2e-43'), (edges, z/expected_z)
            checks += 1
    return checks


def fsmall(a, h):
    # Allow rational synthetic theta truncations and exactly quarter-circle
    # cosines to check conditional and Bernoulli bounds without floats.
    return 1+2*sum(a**(j*j)*(1,0,-1,0)[(j*h) % 4] for j in (1,2,3))


def check_influence():
    cases = 0
    for vals in ([F(1,256), F(1,512)], [F(1,512)]*5, [F(1,128)]):
        b = sum(vals[:min(2,len(vals))])
        for ds in product(range(4), repeat=len(vals)):
            for n1,n2 in product(range(4), repeat=2):
                w,v = [],[]
                for t in range(4):
                    w.append(math.prod(fsmall(a,t+d+(n1 if i < min(2,len(vals)) else 0))
                                       for i,(a,d) in enumerate(zip(vals,ds))))
                    v.append(math.prod(fsmall(a,t+d+(n2 if i < min(2,len(vals)) else 0))
                                       for i,(a,d) in enumerate(zip(vals,ds))))
                p,q = sum(w),sum(v)
                assert sum(abs(a/p-b0/q) for a,b0 in zip(w,v))/2 <= 32*b
                cases += 1
    return cases


def check_fourier():
    checks = 0
    for a in map(mp.mpf, ('0.015625','0.005','0.001','1e-5','1e-20')):
        C = sum(mp.log1p(-a**(2*j)) for j in range(1, 41))
        for k in range(21):
            x = mp.mpf(k)/21
            truth = mp.log(circ(a,x))
            for H in (4,9,17,24):
                series = C+2*sum((-1)**(j+1)*a**j*mp.cos(2*mp.pi*j*x)/
                                 (j*(1-a**(2*j))) for j in range(1,H+1))
                bound = 3*a**(H+1)/((H+1)*(1-a))
                assert abs(series-truth) <= bound+mp.mpf('1e-56')
                checks += 1
    return checks


if __name__ == "__main__":
    print("PASS quotient metric/determinant and vertex integral:", check_integral())
    print("PASS rational conditional influence:", check_influence())
    print("PASS positive scalar log-Fourier tails:", check_fourier())
