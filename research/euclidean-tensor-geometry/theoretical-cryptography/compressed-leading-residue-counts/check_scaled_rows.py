#!/usr/bin/env python3
"""Compressed p-adic matrix versus whole small quotient rings."""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random


def v(z, p):
    a, b = z.numerator, z.denominator
    if not a:
        return None
    ans = 0
    while a % p == 0:
        a //= p
        ans += 1
    while b % p == 0:
        b //= p
        ans -= 1
    return ans


def unit(z, p):
    a, b = z.numerator, z.denominator
    while a % p == 0:
        a //= p
    while b % p == 0:
        b //= p
    return a * pow(b, -1, p) % p


def residue(rows, depths, n, p):
    m = len(rows)
    A = [list(map(F, z)) for z in rows]
    A += [[F(int(i == j)) for j in range(n)] for i in range(n)]
    h = list(depths) + [0] * n
    B = [r[:] for r in A]
    live = set(range(m+n))
    cols = set(range(n))
    piv, delta = [], 0
    for _ in range(n):
        z, i, j = max((h[i]-v(B[i][j],p), i, j)
                      for i in live for j in cols if B[i][j])
        piv.append(i)
        delta += z
        for u in live - {i}:
            c = B[u][j]/B[i][j]
            if c:
                assert v(c,p) + h[i] - h[u] >= 0
            B[u] = [a-c*b for a,b in zip(B[u],B[i])]
        live.remove(i)
        cols.remove(j)
    # All representations in the selected original rows, independently solve
    # transpose using a fresh exact elimination.
    T = [[A[i][j] for i in piv] + [x[j] for x in A]
         for j in range(n)]
    for j in range(n):
        i = next(i for i in range(j,n) if T[i][j])
        T[i],T[j] = T[j],T[i]
        T[j] = [x/T[j][j] for x in T[j]]
        for i in range(n):
            if i != j:
                c = T[i][j]
                T[i] = [a-c*b for a,b in zip(T[i],T[j])]
    R = []
    for i in range(m):
        row = []
        for j,t in enumerate(piv):
            c = T[j][n+i]
            if not c:
                row.append(0)
                continue
            z = v(c,p) + h[t] - h[i]
            assert z >= 0
            row.append(unit(c,p) if not z else 0)
        R.append(tuple(row))
    return delta, R


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def normal_count(R, groups, n, q):
    return sum(all(any(dot(R[i],x) % q for i in ids) for ids in groups)
               for x in product(range(q),repeat=n))


def ring_checks():
    rng = Random(329588)
    panels = volumes = rank_checks = anchors = 0
    for p,n in ((2,1),(2,2),(2,3),(3,1),(3,2),(5,1),(5,2)):
        for trial in range(18):
            m = 1 + trial % 5
            rows = [[rng.randint(-7,7) for _ in range(n)] for i in range(m)]
            depths = [rng.randrange(3 if n<3 else 2) for i in range(m)]
            L = 1+max(depths)
            if trial%3==0:
                # last explicit unit coordinate, used as an affine anchor
                rows.append([0]*(n-1)+[1]); depths.append(0); m += 1
            D,R = residue(rows,depths,n,p)
            groups = [(i,) for i in range(m)] if trial%2 else [
                      tuple(range(i,min(m,i+2))) for i in range(0,m,2)]
            if trial%3==0:
                groups.append((m-1,))
            P = p**L
            rhs = pre = affine = 0
            for x in product(range(P),repeat=n):
                zz = [dot(b,x) for b in rows]
                if any(a%p**h for a,h in zip(zz,depths)):
                    continue
                pre += 1
                f = [a//p**h % p for a,h in zip(zz,depths)]
                if all(any(f[i] for i in g) for g in groups):
                    rhs += 1
                    affine += x[-1]==1
            C = normal_count(R,groups,n,p)
            assert pre==p**(n*L-D)
            assert rhs==C*p**(n*L-D-n)
            if trial%3==0:
                assert rhs==(p-1)*p**(L-1)*affine
                if any(R[-1]):
                    assert D<=(n-1)*(L-1)
                anchors += 1
            for z in ((0,),tuple(range(m)),tuple(range(0,m,2))):
                Dz,_ = residue(rows,[h+(i in z) for i,h in enumerate(depths)],n,p)
                solutions = sum(not any(dot(R[i],x)%p for i in z)
                                for x in product(range(p),repeat=n))
                assert solutions==p**(n-(Dz-D))
                rank_checks += 1
            volumes += pre
            panels += 1
    return panels,volumes,rank_checks,anchors


def unramified_controls():
    # Z/8[T]/(T^2+T+1) at the depth-one jump on one linear edge.
    # Enumerate in the entire quotient ring rather than the pivot lattice.
    out = []
    for j in (0,1):
        p = 2; q = 4; L = 3; P = p**L
        counts = [0,0,0]
        for u,v,s,t in product(range(P),repeat=4):
            vals = [(u,v),(s,t),(u+2*s,v+2*t)]
            hh = (1,0,1+j)
            if any(any(a%2**h for a in x) for x,h in zip(vals,hh)):
                continue
            counts[0] += 1
            obs = [tuple(a//2**h%2 for a in x) for x,h in zip(vals,hh)]
            if all(any(x) for x in obs):
                counts[1] += 1
            # a genuine extension coefficient theta: x+y theta
            z = ((u-t)%P,(v+s-t)%P)
            if z[0]%2 or z[1]%2:
                counts[2] += 1
        R = [(1,0),(0,1),(1,1)] if j==0 else [(1,0),(1,0),(0,1)]
        # q-vectors are genuinely F4; these reduced coefficients lie in F2.
        c = sum(all(((x if a else 0)^(y if b else 0))
                    for a,b in R) for x,y in product(range(4),repeat=2))
        d = 1+j
        assert counts[0]==q**(2*L-d)
        assert counts[1]==c*q**(2*L-d-2)
        out.append(tuple(counts))
    # theta times a unit coordinate, direct nonzero line test modulo 2.
    assert sum(bool(x ^ ((0,2,3,1)[y])) for x,y in product(range(4),repeat=2))==12
    return out


def huge_checks():
    h = 1<<1000
    for p in (2,3,5):
        a = 7
        rows = [(1,0),(1,p**a),(0,1)]
        for j in (0,1):
            D,R = residue(rows,[h,h+j,h-a],2,p)
            assert D == 2*h-a+j
            C = normal_count(R,[(0,),(1,),(2,)],2,p)
            assert C == (p-1)*(p-2 if not j else p-1)
    return 6,h.bit_length()


if __name__ == "__main__":
    print("Integer quotient panels / lattice points / tightened ranks / affine anchors:", *ring_checks())
    print("Unramified quadratic quotient controls:", *unramified_controls())
    print("Never-expand depth profiles / depth bit length:", *huge_checks())
