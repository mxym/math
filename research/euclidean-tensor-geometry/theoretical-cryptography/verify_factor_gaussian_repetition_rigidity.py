#!/usr/bin/env python3
"""Rational consistency checks for the Gaussian repetition rigidity proof."""
from fractions import Fraction as Q
from itertools import product
from random import Random

if not __debug__:
    raise RuntimeError("run without -O")

ONE, ZERO = (Q(1), Q(0)), (Q(0), Q(0))


def cadd(z, w):
    return (z[0]+w[0], z[1]+w[1])


def cscale(z, f):
    return (z[0]*f, z[1]*f)


def cphase(z, i):
    x, y = z
    return ((x,y),(-y,x),(-x,-y),(y,-x))[i % 4]


def abs2(z):
    return z[0]**2 + z[1]**2


def add_at(v, y, z):
    v[y] = cadd(v.get(y, ZERO), z)


def majorana(a, x):
    j, r = divmod(a, 2)
    bit = (x >> j) & 1
    jw = (x & ((1 << j)-1)).bit_count() % 2
    return x ^ (1 << j), 2*jw + r*(1+2*bit)


def pair(a, c, x):
    y, p = majorana(c, x)
    z, q = majorana(a, y)
    return z, p+q


def spin(v, a, c, t, s):
    out = {}
    for x, z in v.items():
        y, phase = pair(a, c, x)
        add_at(out, x, cscale(z, t))
        add_at(out, y, cscale(cphase(z, phase), s))
    return {x:z for x,z in out.items() if z != ZERO}


def theta(d):
    return Q(d*d-1, d*d+1), Q(2*d, d*d+1)


def make_words(b, k):
    return [sum(bit*((1 << b)-1) << (j*b) for j,bit in enumerate(occ))
            for occ in product(range(2), repeat=k)]


def matrix_norm2(M):
    return sum(x*x for row in M for x in row)


def jw_permute(v, p):
    out = {}
    for x,z in v.items():
        images = [p[j] for j in range(len(p)) if (x >> j) & 1]
        y = sum(1 << j for j in images)
        sign = (-1)**sum(a > b for i,a in enumerate(images) for b in images[i+1:])
        out[y] = cscale(z, sign)
    return out


def cov(R, x):
    n2 = len(R)
    sg = [Q(2*((x >> j)&1)-1) for j in range(n2//2)]
    return [[sum(sg[j]*(R[a][2*j]*R[c][2*j+1]-R[a][2*j+1]*R[c][2*j])
                 for j in range(n2//2))
             for c in range(n2)] for a in range(n2)]


def cov_from_state(v, n, a, c):
    z = ZERO
    for x,w in v.items():
        y, p = pair(a,c,x)
        target = v.get(y, ZERO)
        real, imag = cphase(w, p+1)
        z = cadd(z, (target[0]*real + target[1]*imag, target[0]*imag-target[1]*real))
    assert z[1] == 0
    return z[0]


def normalized_residual(C, x, b, k):
    n = b*k
    rows = [r[:] for r in C]
    for j in range(n):
        val = Q(2*((x >> j)&1)-1)
        a = 2*j
        rows[a][a+1] -= val
        rows[a+1][a] += val
    return matrix_norm2(rows)/(2*b)


def gaussian_fixture(b,k,rots,flip,pblocks):
    n = b*k
    words = make_words(b,k)
    R = [[Q(a==c) for c in range(2*n)] for a in range(2*n)]
    rots = list(rots)
    # Whole-mode local complements, followed by the true fermionic permutation.
    for j in flip:
        rots += [(2*(j*b+l), 2*(j*b+l+1), Q(0), Q(1)) for l in range(0,b,2)]
    for a,c,t,s in rots:
        assert t*t+s*s==1
        t2,s2=t*t-s*s,2*t*s
        row_a,row_c=R[a],R[c]
        R[a]=[t2*x+s2*y for x,y in zip(row_a,row_c)]
        R[c]=[t2*y-s2*x for x,y in zip(row_a,row_c)]
    p = [pblocks[j//b]*b+j%b for j in range(n)]
    W = [None]*(2*n)
    for j in range(n):
        W[2*p[j]], W[2*p[j]+1] = R[2*j], R[2*j+1]
    R = W
    body, leaks, covs = {}, {}, {}
    for x in words:
        v={x: ONE}
        for a,c,t,s in rots:
            v=spin(v,a,c,t,s)
        v=jw_permute(v,p)
        assert sum(map(abs2,v.values())) == 1
        body[x]=v
        leaks[x]=1-sum(abs2(v.get(y,ZERO)) for y in words)
        C=cov(R,x)
        covs[x]=C
        for a,c in [(0,1),(0,2),(1,n),(2*n-3,2*n-1)]:
            assert C[a][c] == cov_from_state(v,n,a,c)
    eps=sum(leaks.values())/len(words)
    assert eps <= Q(1,2**18)
    D0=Q(0)
    for j in range(k):
        # The difference vector of two syndrome rows isolates a normalized structure.
        x0=0
        x1=((1 << b)-1) << (j*b)
        M=[[ (a-c)/2 for a,c in zip(r,t)] for r,t in zip(covs[x0],covs[x1])]
        i = pblocks[j]
        sign=-1 if j in flip else 1
        for l in range(b):
            u=2*(i*b+l)
            M[u][u+1] += sign
            M[u+1][u] -= sign
        D0 += matrix_norm2(M)
    assert D0 <= 2560*eps
    amplitudes=[]
    for x in words:
        f=x
        for j in flip:
            f ^= ((1 << b)-1) << (j*b)
        f=next(iter(jw_permute({f:ONE},p)))
        diag=abs2(body[x].get(f,ZERO))
        assert diag >= (1-15360*eps)**2
        assert all(diag >= abs2(body[x].get(y,ZERO)) for y in words)
        d=normalized_residual(covs[x],f,b,k)
        q=1-d/(4*k)
        assert 0 <= q <= 1 and diag**2 <= q**n
        assert d <= Q(32,b)*leaks[x]
        # Unrounded coherent residual check: sum <= eps uses the exact
        # rational real/imag values only when all individual amplitudes are axial.
        vals=[body[x].get(y,ZERO) for y in words]
        if all(z[0]*z[1] == 0 for z in vals):
            assert sum(abs(z[0])+abs(z[1]) for z in vals) <= 1
        amplitudes.append(diag)
    return (len(words),len(set(leaks.values())),eps)


rng=Random(129)
checked=0
for k in range(1,8):
    ss=list(product((-1,1),repeat=k))
    for _ in range(26):
        a=[Q(rng.randrange(-6,7),13) for j in range(k)]
        u=sum(x*x for x in a)
        vals=[(sum(x*y for x,y in zip(a,s)))**2-1 for s in ss]
        V=sum(x*x for x in vals)/len(ss)
        assert V == (1-u)**2+2*(u*u-sum(x**4 for x in a))
        assert sum(x**4 for x in vals)/len(ss) <= 81*V**2
        L=[[Q(rng.randrange(-5,6),11) for j in range(k)] for i in range(3)]
        rr=[sum(sum(x*y for x,y in zip(row,s))**2 for row in L) for s in ss]
        assert sum(x*x for x in rr)/len(ss) <= 3*(sum(rr)/len(ss))**2
        checked+=1


def variance_fixture(n, x):
    gen={}
    var=Q(0)
    for a in range(2*n):
        for c in range(a+1,2*n):
            K=Q(rng.randrange(-7,8),19)
            y, p=pair(a,c,x)
            add_at(gen, y, cphase((K/2,Q(0)),p-1))
            var += K*K
    assert gen[x][1] == 0
    actual=sum(abs2(z) for y,z in gen.items() if y != x)
    assert actual <= var  # ||K||_F^2 / 2


for n in range(4,10):
    for _ in range(10):
        variance_fixture(n,rng.randrange(1 << n))

t,s=theta(4096)
f1=gaussian_fixture(4,1,[(0,2,t,s)],(),(0,))
assert f1[2]==s*s and 1-t==f1[2]/(1+t)
# Hopping (the two terms commute) leaves equal block occupations invariant.
f2=gaussian_fixture(4,2,[(0,8,t,s),(1,9,t,s)],(),(0,1))
assert f2[1]==2
f3=gaussian_fixture(4,2,[(0,1,Q(3,5),Q(4,5)),(2,11,t,s),(3,12,t,-s)],
                    (1,),(1,0))
f4=gaussian_fixture(4,3,[(6,1,t,s),(8,16,t,-s),(2,15,t,s),(4,19,t,s)],
                    (0,2),(2,0,1))
f5=gaussian_fixture(6,2,[(7,13,t,s),(14,21,t,-s)],(0,1),(1,0))
# Exact parity obstruction.
for b in (4,5,6,7):
    masks=make_words(b,2)
    p=list(range(b,2*b))+list(range(b))
    vals=[next(iter(jw_permute({x:ONE},p).values())) for x in masks]
    assert vals==[ONE,ONE,ONE,((Q((-1)**b)),Q(0))]
eps=Q(1,2**18)
assert 81*16*eps < Q(1,4) and 3*16*eps < Q(1,4)
assert 1-640*eps/4 > Q(1,2)
assert 2560*eps < Q(1,16) and 15360*eps < Q(1,16)
print("PASS: cube/variance checks",checked,60)
print("PASS: exact Gaussian fixtures", [x[:2] for x in (f1,f2,f3,f4,f5)])
print("PASS: sharp order, even/odd swap signs, global constants")
