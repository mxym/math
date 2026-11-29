"""Exact finite checks for FactorIntegratedExcitationAction.md (standard Python)."""
from fractions import Fraction as F
from itertools import product
from math import comb
from random import Random

if not __debug__:
    raise RuntimeError("run in normal Python mode, not with -O")

ID = ((F(1), F(0)), (F(0), F(1)))
X = ((F(0), F(1)), (F(1), F(0)))
Z = ((F(1), F(0)), (F(0), F(-1)))
N1 = ((F(0), F(0)), (F(0), F(1)))
A = ((F(1), F(2)), (F(2), F(3)))
B = ((F(0), F(-3, 2)), (F(-3, 2), F(5, 2)))


def prod(xs):
    z = F(1)
    for x in xs:
        z *= x
    return z


def kmat(n, factors, c=F(1)):
    return [[c * prod(factors.get(i, ID)[(x >> i) & 1][(y >> i) & 1]
                      for i in range(n))
             for y in range(1 << n)] for x in range(1 << n)]


def addmats(ms):
    return [[sum(z[i][j] for z in ms)
             for j in range(len(ms[0]))] for i in range(len(ms[0]))]


def mm(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)]
            for row in a]


def mv(a, v):
    return [sum(x*y for x, y in zip(row, v)) for row in a]


def plus(a, b, c=F(1)):
    return [x + c*y for x, y in zip(a, b)]


def sc(v, c):
    return [c*x for x in v]


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def cut(v, m):
    return [x if i.bit_count() <= m else F(0) for i, x in enumerate(v)]


def compress(h, m):
    return [[a if max(i.bit_count(), j.bit_count()) <= m else F(0)
             for j, a in enumerate(r)] for i, r in enumerate(h)]


def series(h, v, degree):
    a = [v]
    for r in range(degree):
        a.append(sc(mv(h, a[-1]), F(1, r+1)))
    return a


def verify_geometric_filtration():
    rng = Random(143)
    tested_band = tested_coeff = genuine_noncomm = tested_boundary = 0
    n = 3
    d = 1 << n
    dims = [i.bit_count() for i in range(d)]
    ref = [F(1)] + [F(0)] * (d-1)
    # Real symmetric directions are enough to cover every permitted count shift.
    # Each matrix is independently assembled by its actual Kronecker entries.
    for _ in range(10):
        hg = []
        for _ in range(2):
            ts = []
            preserving_ts = []
            for i in range(n):
                for args in [(i,), *((i,j) for j in range(i+1,n))]:
                    factors = {k: rng.choice((X, Z, A, B, N1)) for k in args}
                    term = kmat(n, factors, F(rng.randrange(-6, 7), 7))
                    ts.append(term)
                    mask = sum(1 << k for k in args)
                    preserving_ts.append([
                        [a if (i & mask).bit_count() == (j & mask).bit_count()
                         else F(0) for j, a in enumerate(row)] for i,row in enumerate(term)])
            h = addmats(ts)
            hp = addmats(preserving_ts)
            hg.append(h)
            ho = [[a-b for a,b in zip(a0,b0)] for a0,b0 in zip(h,hp)]
            assert h == [list(r) for r in zip(*h)]
            for i, j in product(range(d), repeat=2):
                shift = dims[i] - dims[j]
                assert abs(shift) <= 2 or h[i][j] == 0
                assert hp[i][j] == (h[i][j] if shift % 3 == 0 else 0)
                assert ho[i][j] == (h[i][j] if shift else 0)
                tested_band += 1
            hv = mv(h, ref)
            assert mv(hp, ref) == sc(ref, h[0][0])
            assert dot(hv,hv)-h[0][0]**2 == dot(mv(ho,ref),mv(ho,ref))
            # The analytic commutator weights use this exact pairwise identity
            # and a pointwise Young inequality; check both orientations.
            for z in (F(7, 5), F(17, 10), F(2)):
                aa = [F(rng.randrange(-13,14), 7) for _ in range(d)]
                bb = [F(rng.randrange(-13,14), 5) for _ in range(d)]
                ww = [z**s for s in dims]
                lhs = 2 * sum(aa[i]*h[i][j]*bb[j]*(ww[i]-ww[j])
                              for i,j in product(range(d),repeat=2))
                rhs = 2 * sum(h[i][j]*(aa[i]*bb[j]-aa[j]*bb[i])*(ww[i]-ww[j])
                              for i,j in product(range(d),repeat=2) if dims[i]>dims[j])
                assert lhs == rhs
        h1, h2 = hg
        genuine_noncomm += (mm(h1,h2) != mm(h2,h1))
        for m in range(n+1):
            p1, p2 = compress(h1,m), compress(h2,m)
            v1, u1 = series(h1,ref,4), series(p1,ref,4)
            for first_order,(v0,u0) in enumerate(zip(v1,u1)):
                v2, u2 = series(h2,v0,4), series(p2,u0,4)
                z = plus(cut(v0,m),u0,F(-1))
                for k,(v,u) in enumerate(zip(v2,u2)):
                    assert plus(cut(v,m),u,F(-1)) == z
                    if 2*(first_order+k) <= m:
                        assert v == u
                    tested_coeff += 1
                    escaped = plus(v,cut(v,m),F(-1))
                    drive = cut(mv(h2,escaped),m)
                    only_near = cut(escaped,m+2)
                    assert drive == cut(mv(h2,only_near),m)
                    tested_boundary += any(drive)
                    z = sc(plus(mv(p2,z),drive),F(1,k+1))
    assert (tested_band, tested_coeff, genuine_noncomm) == (1280,1000,10)
    assert tested_boundary > 0
    return tested_band, tested_coeff, genuine_noncomm, tested_boundary


def verify_product_readout():
    # Explicit rational local columns need not be orthogonal. Check all
    # readout prefix contractions using their true local metrics.
    n = 4
    R = [((F(1),F(2+i,7)),(F(i,11),F(1))) for i in range(n)]
    C = {0: F(7,8),1: F(1,3),2: F(-2,5),4: F(1,7),9: F(1,13),10: F(5,9)}
    V = [((F(3,5),F(-4,5)),(F(4,5),F(3,5))) if i%2 else ID for i in range(n)]
    state = [sum(c*prod(R[i][(k>>i)&1][(x>>i)&1] for i in range(n))
                 for x,c in C.items()) for k in range(1<<n)]
    meas = [sum(state[k]*prod(V[i][(z>>i)&1][(k>>i)&1]
                             for i in range(n)) for k in range(1<<n))
            for z in range(1<<n)]
    local = [mm(v,r) for v,r in zip(V,R)]
    assert dot(meas,meas) == dot(state,state)
    checked = 0
    for sz in range(n+1):
        for p in range(1<<sz):
            mask = (1 << sz) - 1
            def matelt(i,x,y):
                xx = (x>>i)&1
                yy = (y>>i)&1
                if i < sz:
                    r = (p>>i)&1
                    return local[i][r][xx] * local[i][r][yy]
                return sum(rr[xx]*rr[yy] for rr in R[i])
            direct = sum(meas[k]**2 for k in range(1<<n) if k&mask == p)
            contract = sum(c*b*prod(matelt(i,x,y) for i in range(n))
                           for x,c in C.items() for y,b in C.items())
            assert direct == contract
            checked += 1
    assert checked == 31
    return checked


def verify_growth_examples():
    # On a control-target pair, K^2 is the control projector. Thus
    # exp(-i*pi*K/2) = I-K^2-i*K, with two visibly exclusive branches.
    k = kmat(2,{0:N1,1:X})
    i = kmat(2,{})
    kk = mm(k,k)
    assert mm(k,kk) == k
    unit_re = addmats([i,[[-x for x in row] for row in kk]])
    unit_im = [[-x for x in row] for row in k]
    for s in range(4):
        col0,col1 = [row[s] for row in unit_re], [row[s] for row in unit_im]
        if s&1:
            assert col0 == [0]*4 and col1 == [-int(j==s^2) for j in range(4)]
        else:
            assert col1 == [0]*4 and col0 == [int(j==s) for j in range(4)]
    support = {0}
    checks = 0
    for level in range(10):
        width = 1 << level
        pairs = [(a,a+width) for a in range(width)]
        assert len({a for e in pairs for a in e}) == 2*len(pairs)
        assert all(a in support and b not in support for a,b in pairs)
        # Coupling permutation in active label space consists of disjoint swaps.
        jrows = {a:b for a,b in pairs} | {b:a for a,b in pairs}
        assert all(jrows[jrows[a]] == a for a in jrows)
        support |= {b for _,b in pairs}
        assert support == set(range(2*width))
        checks += len(pairs)
    for n in (3,8,31):
        for p in (F(1,9),F(2,7),F(9,10)):
            masses = [comb(n,x)*p**x*(1-p)**(n-x) for x in range(n+1)]
            mean = n*p
            assert sum(masses) == 1
            assert sum(x*masses[x] for x in range(n+1)) == mean
            assert sum((x-mean)**2*masses[x] for x in range(n+1)) == n*p*(1-p)
    return checks, len(support), 9


if __name__ == "__main__":
    print("bands, coefficients, noncommuting segments, nonzero boundary drives:",
          *verify_geometric_filtration())
    print("exact product prefix probabilities:",verify_product_readout())
    print("fanout pairs, final excitations, binomial fixtures:",*verify_growth_examples())
    print("PASS")
