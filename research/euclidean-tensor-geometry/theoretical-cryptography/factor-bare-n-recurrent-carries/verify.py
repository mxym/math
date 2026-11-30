#!/usr/bin/env python3
"""Fixed exact checks of carry identities and recurrence interpolation.

No external input is accepted. This is not an integer factorization routine.
"""
from fractions import Fraction as Q
from itertools import product
from math import comb, isqrt


def solve(rows, d):
    a = [list(map(Q, row)) for row in rows]
    pivots = []
    t = 0
    for j in range(d):
        k = next((i for i in range(t, len(a)) if a[i][j]), None)
        if k is None:
            continue
        a[t], a[k] = a[k], a[t]
        u = a[t][j]
        a[t] = [x/u for x in a[t]]
        for i, row in enumerate(a):
            if i != t and row[j]:
                h = row[j]
                a[i] = [x-h*y for x,y in zip(row,a[t])]
        pivots.append(j)
        t += 1
    if any(not any(row[:d]) and row[-1] for row in a):
        return None
    out = [Q(0)]*d
    for i,j in enumerate(pivots):
        out[j] = a[i][-1]
    return out


def repeat(seed, coef, m):
    if not coef:
        return (0,)*m
    d = len(coef)
    x = list(seed)
    assert len(x) == d
    while len(x) < m:
        x.append(sum(a*b for a,b in zip(coef,x[-d:])))
    return tuple(x[:m])


def rec(seq, r, m):
    for d in range(r+1):
        if d == 0:
            if not any(seq):
                return (), (0,)*m
            continue
        rows = [seq[i:i+d+1] for i in range(len(seq)-d)]
        c = solve(rows, d)
        if c is not None:
            y = repeat(seq[:d], c, m)
            assert y[:len(seq)] == tuple(seq)
            return tuple(c), y
    return None


def eval_digits(a,b):
    z=0
    for t in reversed(a):
        z=z*b+t
    return z


def digits(v,b):
    out=[]
    while v:
        v,r=divmod(v,b)
        out.append(r)
    return out


def carry(w,b):
    cs=[]
    ds=[]
    u=0
    for z in w:
        u,d=divmod(z+u,b)
        cs.append(u)
        ds.append(d)
    assert u==0
    return list(reversed(cs)), ds


def exact_examples():
    b=2
    count=0
    for m in range(6,100):
        for c in ([i % 2 for i in range(m)], [0]+[2**(i-1) for i in range(1,m)]):
            assert all(x+1<=b*(y+1) for x,y in zip(c[1:],c))
            z=list(reversed(c))
            w=[1+b*x-(z[i-1] if i else 0) for i,x in enumerate(z)]
            assert min(w)>=0 and eval_digits(w,b)==b**m-1
            c2,d=carry(w,b)
            assert c2==c and d==[1]*m
            r=rec(c[:4],2,m)
            assert r is not None and r[1]==tuple(c)
            count+=1
    p,q=11,900557659
    assert all(not any(x%i==0 for i in range(2,isqrt(x)+1)) for x in (p,q))
    n=p*q
    w=[0]*n.bit_length()
    for i,x in enumerate(digits(p,b)):
        for j,y in enumerate(digits(q,b)):
            w[i+j]+=x*y
    assert eval_digits(w,b)==n
    c,d=carry(w,b)
    assert d==digits(n,b)
    assert c==[0]+[ [1,1,1,2,1][i%5] for i in range(32) ]+[0]
    poly,u=rec(c[1:11],5,32)
    assert u==tuple(c[1:33]) and poly==(1,0,0,0,0)
    return count, len(c)


def uniqueness():
    prefixes={}
    cases=0
    for r in range(1,4):
        for cc in product(range(-2,3),repeat=r):
            for aa in product(range(-1,2),repeat=r):
                x=repeat(aa,cc,2*r+8)
                p=(r,x[:2*r])
                if p not in prefixes:
                    prefixes[p] = rec(p[1],r,len(x))
                assert prefixes[p] is not None and prefixes[p][1]==x
                cases+=1
    return cases,len(prefixes)


def stable_coefficients():
    # Direct complete-homogeneous checks on known rational roots; small
    # near-unit bounds, sign cancellation, multiplicities and zero roots.
    n=18
    roots=(Q(0), Q(1), Q(-1), Q(19,18), Q(-20,19))
    checks=0
    for k in range(1,5):
        for rr in product(roots,repeat=k):
            h=[Q(1)]+[Q(0)]*n
            for a in rr:
                for j in range(1,n+1):
                    h[j]+=a*h[j-1]
            lam=max(abs(a) for a in rr)
            for j,a in enumerate(h):
                assert abs(a)<=comb(j+k-1,k-1)*lam**j
                checks+=1
    return checks


if __name__=="__main__":
    print("PASS symbolic and fixed-prime arithmetic:", *exact_examples())
    print("PASS recurrence instances / distinct prefixes:", *uniqueness())
    print("PASS complete homogeneous coefficient bounds:",stable_coefficients())
