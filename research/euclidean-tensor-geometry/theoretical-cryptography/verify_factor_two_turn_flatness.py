#!/usr/bin/env python3
"""Exact tests for FactorTwoTurnFlatnessRigidity.md (no dependencies)."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from random import Random

if not __debug__:
    raise RuntimeError("Use normal Python, without -O.")


def norm(z):
    return z[0]*z[0]+z[1]*z[1]


def reprod(a, b):
    return a[0]*b[0]+a[1]*b[1]


def improd(a, b):
    return a[1]*b[0]-a[0]*b[1]


def diagnostic(v):
    n = len(v)
    z = sum(map(norm, v))
    assert z > 0
    s0 = sum(abs(n*norm(x)-z) for x in v)
    s1 = []
    s2 = []
    for a in range(n):
        lhs = 0
        for x in range(n):
            u, w = v[x], v[x^a]
            lhs += abs(n*((u[0]-w[1])**2+(u[1]+w[0])**2)-2*z)
        s1.append(lhs)
        row = []
        for b in range(n):
            lhs = 0
            for x in range(n):
                u, v1, v2, w = v[x], v[x^a], v[x^b], v[x^a^b]
                A = u[0]-v1[1]-v2[1]-w[0]
                B = u[1]+v1[0]+v2[0]-w[1]
                lhs += abs(n*(A*A+B*B)-4*z)
            row.append(lhs)
        s2.append(row)
    return z,s0,s1,s2


def coefficients(v):
    n = len(v)
    cases = 0
    for x,a,b in product(range(n), repeat=3):
        A,B,C,D = v[x],v[x^a],v[x^b],v[x^a^b]
        vals = []
        for r,s in product((1,-1), repeat=2):
            z = (A[0]-r*B[1]-s*C[1]-r*s*D[0],
                 A[1]+r*B[0]+s*C[0]-r*s*D[1])
            vals.append((r,s,norm(z)))
        assert sum(x[2] for x in vals) == 4*sum(map(norm, (A,B,C,D)))
        assert sum(r*y for r,s,y in vals) == 8*(improd(A,B)+improd(C,D))
        assert sum(r*s*y for r,s,y in vals) == 8*(reprod(B,C)-reprod(A,D))
        cases += 1
    return cases


def occupation(v,z):
    n = len(v)
    def point(xi):
        a=b=0
        for x,(r,s) in enumerate(v):
            e = -1 if (x & xi).bit_count() % 2 else 1
            a += e*r
            b += e*s
        return Q(a*a+b*b,n*z)
    r = [point(xi) for xi in range(n)]
    assert sum(r) == 1
    return r


def total_uniform(n,z,matrix):
    return Q(sum(map(sum, matrix)),8*z*n**3)


def gf_mul(a,b,f):
    t = 0
    top = 1 << (f.bit_length()-1)
    while b:
        if b & 1:
            t ^= a
        a <<= 1
        if a & top:
            a ^= f
        b >>= 1
    return t


def field_dirs(n):
    # For the tested n only; these are irreducibles in degrees 2..5.
    polys = {2:7,3:11,4:19,5:37,6:67}
    m = (4*n-1).bit_length()
    F = polys[m]
    q = 1 << m
    assert 4*n <= q < 8*n
    M = [[gf_mul(i,j,F) for j in range(q)] for i in range(q)]
    assert all(len(set(M[i])) == q for i in range(1,q))
    tr = []
    for a in range(q):
        t,v = 0,a
        for _ in range(m):
            t ^= v
            v = M[v][v]
        assert t in (0,1)
        tr.append(t)
    walks = Counter()
    for a,t in product(range(q), repeat=2):
        out, pw = 0,a
        for j in range(n):
            out |= tr[pw] << j
            pw = M[pw][t]
        walks[out] += 1
    assert sum(walks.values()) == q*q
    for xi in range(1,1<<n):
        b = sum((-1 if (x & xi).bit_count()%2 else 1)*w for x,w in walks.items())
        assert 0 <= 4*b < q*q
    return walks


def finite_metric(N,z,m0,m1,m2,weights):
    k = sum(weights.values())
    d0 = Q(m0,2*N*z)
    d1 = Q(sum(m1[a]*w for a,w in weights.items()),4*N*z*k)
    d2 = Q(sum(m2[a][b]*u*v for a,u in weights.items() for b,v in weights.items()),
           8*N*z*k*k)
    return d0,d1,d2


def verify(v, weights):
    N=len(v)
    z,m0,m1,m2 = diagnostic(v)
    occ = occupation(v,z)
    best=1-max(occ)
    U = total_uniform(N,z,m2)
    A,B,C = finite_metric(N,z,m0,m1,m2,weights)
    L=A+B+C
    assert best <= 334*U and U*U <= best
    assert best <= 180*L and L*L <= 9*best
    return (occ,best,U,A,B,C)


def sign_cases(ds):
    tested = 0
    for dim in (1,2,3):
        N=1<<dim
        for word in product((1,-1), repeat=N):
            v = [(x,0) for x in word]
            occ,de,U,A,B,C = verify(v,ds[dim])
            curvature = 1-sum(x*x for x in occ)
            assert A == B == 0
            assert 4*U == curvature
            assert 16*4*C >= 9*curvature
            assert de <= 4*U
            tested+=1
    for dim in (2,4,6):
        N=1<<dim
        q=(1<<(dim//2))-1
        v=[((-1 if ((x&q)&(x>>(dim//2))).bit_count()%2 else 1),0) for x in range(N)]
        occ,de,U,A,B,C = verify(v,ds[dim])
        assert all(x == Q(1,N) for x in occ)
        assert de == 4*U and U > 0
        tested+=1
    return tested


def complex_cases(ds):
    rand=Random(169)
    checked=0
    full=0
    for dim,L in ((1,80),(2,100),(3,45),(4,12),(5,4)):
        N=1<<dim
        for j in range(L):
            v=[(rand.randint(-5,5), rand.randint(-5,5)) for _ in range(N)]
            if j%5==0:
                v=[(0,0)]*N
                v[j%N]=(2,-3)
            elif j%5==1:
                v=[(1,0)]*N
                v[j%N]=(1,1)
            elif j%5==2:
                v=[(3,4) if (j&x).bit_count()%2 else (4,3) for x in range(N)]
            if not any(map(norm,v)):
                continue
            verify(v, ds[dim])
            if j in (0,1,2,3):
                full += coefficients(v)
            checked+=1
    return checked,full


if __name__ == "__main__":
    dirs={n:field_dirs(n) for n in (1,2,3,4,5,6)}
    print("EXACT sign cases",sign_cases(dirs))
    print("EXACT complex cases, sign coefficient identities",*complex_cases(dirs))
    print("EXACT small-bias supports",*[len(dirs[n]) for n in sorted(dirs)])
    print("PASS")
