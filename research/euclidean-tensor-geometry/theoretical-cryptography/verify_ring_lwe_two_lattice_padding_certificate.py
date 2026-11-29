#!/usr/bin/env python3
"""Exact finite checks for forward padding identities; no Gaussian sampler."""
from fractions import Fraction as F
from itertools import product
from random import Random


def tr(A):
    return tuple(zip(*A))


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def mm(A,B):
    return tuple(tuple(dot(row,col) for col in tr(B)) for row in A)


def mv(A,z):
    return tuple(dot(row,z) for row in A)


def plus(A,B):
    return tuple(tuple(a+b for a,b in zip(x,y)) for x,y in zip(A,B))


def scl(k,A):
    return tuple(tuple(k*a for a in row) for row in A)


def eye(n):
    return tuple(tuple(int(j==i) for j in range(n)) for i in range(n))


def invert(A):
    n=len(A)
    r=[list(map(F,ai))+list(ei) for ai,ei in zip(A,eye(n))]
    for i in range(n):
        z=next(j for j in range(i,n) if r[j][i])
        r[i],r[z]=r[z],r[i]
        scale=r[i][i]
        r[i]=[x/scale for x in r[i]]
        for j in range(n):
            if j!=i:
                scale=r[j][i]
                r[j]=[x-scale*y for x,y in zip(r[j],r[i])]
    return tuple(tuple(row[n:]) for row in r)


def minus(x,y):
    return tuple(a-b for a,b in zip(x,y))


def quad(x,A):
    return dot(x,mv(A,x))


def rank(row):
    p={}
    for r in row:
        r=list(map(F,r))
        for j in range(len(r)):
            x=r[j]
            if not x:
                continue
            if j not in p:
                p[j]=[v/x for v in r]
                break
            r=[a-x*b for a,b in zip(r,p[j])]
    return len(p)


def shapes(rng):
    projections=squares=0
    for D,N in [(1,2),(2,3),(2,4),(3,4)]:
        for _ in range(8):
            A=tuple(e+tuple(rng.randrange(-3,4) for i in range(N-D)) for e in eye(D))
            P=mm(mm(tr(A),invert(mm(A,tr(A)))),A)
            J=plus(eye(N),scl(-1,P))
            assert mm(P,P)==P and mm(J,J)==J and mm(A,J)==scl(0,A)
            aa,bb=F(7,13),F(5,2)
            C0=plus(scl(aa,P),scl(bb,J))
            seen={}
            for z in product(range(-1,2),repeat=N):
                w,v=mv(J,z),mv(P,z)
                assert dot(w,v)==0
                assert quad(z,C0)==aa*dot(v,v)+bb*dot(w,w)
                if w in seen:
                    delta=minus(z,seen[w])
                    assert delta==mv(tr(A),delta[:D])
                else:
                    seen[w]=z
                projections+=1
            for _ in range(10):
                s2=F(rng.randrange(2,30),5)
                t2=s2*(1+sum(dot(ai,ai) for ai in A))
                M=plus(scl(t2,eye(D)),scl(-s2,mm(A,tr(A))))
                C=plus(scl(s2,eye(N)),scl(-s2*s2/t2,mm(tr(A),A)))
                Cinv=invert(C)
                assert Cinv==plus(scl(1/s2,eye(N)),mm(mm(tr(A),invert(M)),A))
                y=tuple(rng.randrange(-3,4) for i in range(D))
                x=tuple(rng.randrange(-3,4) for i in range(N))
                my=mv(scl(s2/t2,tr(A)),y)
                assert dot(x,x)/s2+quad(minus(y,mv(A,x)),invert(M))==dot(y,y)/t2+quad(minus(x,my),Cinv)
                squares+=1
    return projections,squares


def completion(rng):
    n=0
    for r,m in [(1,4),(2,6),(3,9)]:
        for i in range(40):
            X=tuple(tuple(rng.randrange(-2,3) for j in range(m)) for j in range(r))
            V=tuple(tuple(rng.randrange(-2,3) for j in range(r)) for j in range(m))
            E=plus(eye(m),mm(V,X))+scl(-1,X)
            S=plus(mm(tr(E),E),scl(-1,eye(m)))
            rows=X+tr(V)
            assert rank(rows+S)==rank(rows)
            n+=1
    return n


def main():
    rng=Random(455)
    print('PASS projection fibers / exact completions of square / low-rank sectors =',
          *shapes(rng),completion(rng))


if __name__=='__main__':
    main()
