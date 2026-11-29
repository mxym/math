#!/usr/bin/env python3
"""Exact rational checks of the Boolean-corner geometric obstruction."""
from fractions import Fraction as F
from itertools import combinations
from random import Random

if not __debug__:
    raise SystemExit("Run without -O.")


ONE=(F(1),F(0),F(0),F(0))


def mul(p,q):
    w,x,y,z=p
    W,X,Y,Z=q
    return (w*W-x*X-y*Y-z*Z,w*X+x*W+y*Z-z*Y,
            w*Y-x*Z+y*W+z*X,w*Z+x*Y-y*X+z*W)


def inv(p):
    return p[0],-p[1],-p[2],-p[3]


def dot(p,q):
    return sum(x*y for x,y in zip(p,q))


def axis(a,b):
    d=1+a*a+b*b
    return F(0),(1-a*a-b*b)/d,2*a/d,2*b/d


def word(L,axes,x):
    for i,v in enumerate(axes):
        if x>>i&1:
            L=mul(L,v)
    return L


def transported(L,axes,x):
    V=[]
    for i,u in enumerate(axes):
        swap=inv(u) if x>>i&1 else u
        V.append(mul(mul(L,swap),inv(L)))
        if x>>i&1:
            L=mul(L,u)
    return L,V


def replay():
    rng=Random(67183595)
    ncases=0
    ef=mul((F(3,5),F(4,5),F(0),F(0)),axis(F(3,7),F(2,3)))
    assert dot(ef,ef)==1
    for n in range(2,8):
        for _ in range(18):
            U=[axis(F(rng.randrange(-4,5),5),F(rng.randrange(-7,8),8))
               for j in range(n)]
            L=mul((F(8,17),F(0),F(15,17),F(0)),U[0])
            for x in range(1<<n):
                ax,V=transported(L,U,x)
                assert ax==word(L,U,x)
                for i,j in combinations(range(n),2):
                    z=word(L,U,x^(1<<i)^(1<<j))
                    assert mul(mul(V[i],V[j]),ax)==z
                    assert dot(ax,z)==-dot(V[i],V[j])
                    gap=dot(ef,ax)**2-dot(ef,z)**2
                    assert gap*gap<=1-dot(V[i],V[j])**2
                    ncases+=1
    print("transported two-bit and effect tests:",ncases)


def planar():
    count=0
    for n in range(2,11):
        U=[axis(F(i,4*n),F(0)) for i in range(n)]
        best=F(1)
        for x in range(1,1<<n):
            q=word(ONE,U,x)
            gap=1-q[0]*q[0]
            assert gap>=F(1,16*n*n)
            if x.bit_count()&1:
                assert gap==1
            best=min(best,gap)
            count+=1
        assert best<=F(1,n*n)
    print("nonzero subsets in rational planar NOR:",count)


if __name__=="__main__":
    replay()
    planar()
    print("PASS")
