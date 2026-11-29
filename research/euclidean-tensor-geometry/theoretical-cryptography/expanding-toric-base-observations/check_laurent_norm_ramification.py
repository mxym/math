#!/usr/bin/env python3
"""Small finite-free torus norms and Laurent width/ramification controls."""
from fractions import Fraction as F
from itertools import product
from math import gcd
from random import Random


def tr(A):
    return tuple(zip(*A))


def mat(A,B):
    return tuple(tuple(sum(x*y for x,y in zip(r,c)) for c in tr(B)) for r in A)


def vec(A,x):
    return tuple(sum(a*b for a,b in zip(row,x)) for row in A)


def det2(B):
    return B[0][0]*B[1][1]-B[0][1]*B[1][0]


class Field:
    def __init__(self,p,extension=False):
        self.p=p
        self.q=p*p if extension else p
        self.ext=extension
        assert not extension or p==3

    def add(self,x,y):
        p=self.p
        if self.ext:
            return (x+y)%p+p*((x//p+y//p)%p)
        return (x+y)%p

    def neg(self,x):
        p=self.p
        return (-(x%p))%p+p*((-(x//p))%p) if self.ext else (-x)%p

    def mul(self,x,y):
        p=self.p
        if self.ext:
            a,b=x%p,x//p
            c,d=y%p,y//p
            return (a*c-b*d)%p+p*((a*d+b*c)%p)
        return x*y%p

    def pow(self,x,e):
        if e<0:
            assert x
            e%=self.q-1
        y=1
        while e:
            if e%2:
                y=self.mul(y,x)
            x=self.mul(x,x)
            e//=2
        return y

    def prod(self,L):
        t=1
        for x in L:
            t=self.mul(t,x)
        return t

    def sum(self,L):
        t=0
        for x in L:
            t=self.add(t,x)
        return t


def determinant(M,k):
    A=[r[:] for r in M]
    d=1
    for j in range(len(A)):
        i=next((i for i in range(j,len(A)) if A[i][j]),None)
        if i is None:
            return 0
        if i!=j:
            A[i],A[j]=A[j],A[i]
            d=k.neg(d)
        w=A[j][j];d=k.mul(d,w)
        u=k.pow(w,-1)
        for i in range(j+1,len(A)):
            if A[i][j]:
                c=k.neg(k.mul(u,A[i][j]))
                A[i][j:]=[k.add(x,k.mul(c,y)) for x,y in zip(A[i][j:],A[j][j:])]
    return d


def group_norm(B,P,y,k):
    T=tr(B);d=det2(T);n=abs(d)
    a,b=T[0];c,e=T[1]
    C=((e,-b),(-c,a))
    def sig(v):
        return tuple(x%n for x in vec(C,v))
    # This small checker enumerates reps; the proof uses integer Smith.
    R={}
    for v in product(range(n),repeat=2):
        R.setdefault(sig(v),v)
    assert len(R)==n
    reps=list(R.values())
    ix={v:i for i,v in enumerate(reps)}
    M=[[0]*n for _ in range(n)]
    for j,v in enumerate(reps):
        for x,h in P.items():
            u=tuple(a+b for a,b in zip(x,v))
            w=R[sig(u)]
            e2=vec(C,tuple(a-b for a,b in zip(u,w)))
            assert all(x%d==0 for x in e2)
            e2=tuple(x//d for x in e2)
            i=ix[w]
            term=k.prod((h,k.pow(y[0],e2[0]),k.pow(y[1],e2[1])))
            M[i][j]=k.add(M[i][j],term)
    return determinant(M,k)


def mp(x,u,k):
    return k.prod(k.pow(y,a) for y,a in zip(x,u))


def evaluate(P,x,k):
    return k.sum(k.mul(z,mp(x,u,k)) for u,z in P.items())


def toric_norms():
    cases=(
        (((3,1),(1,4)),Field(23)),
        (((3,2),(4,7)),Field(53)),
        (((2,1),(1,3)),Field(11)),
        (((5,1),(1,5)),Field(3,True)),
    )
    checks=inseparable=ker_points=0
    for B,k in cases:
        d=abs(det2(B))
        e=1
        while (d//e)%k.p==0:
            e*=k.p
        kernel=[uv for uv in product(range(1,k.q),repeat=2)
                if all(mp(uv,r,k)==1 for r in B)]
        assert len(kernel)*e==d
        ker_points+=len(kernel)
        polynomials=(
            {(0,0):1,(1,0):2,(0,1):1},
            {(-1,1):1,(2,-2):2,(0,0):1},
            {(0,0):1,(1,1):1,(2,-1):1},
        )
        for P,uv in product(polynomials,((1,1),(2,1),(1,2),(2,3),(3,5))):
            y=tuple(mp(uv,r,k) for r in B)
            right=k.prod(k.pow(evaluate(P,tuple(k.mul(a,b) for a,b in zip(ker,uv)),k),e)
                         for ker in kernel)
            assert group_norm(B,P,y,k)==right
            pull={vec(tr(B),z):v for z,v in P.items()}
            assert group_norm(B,pull,y,k)==k.pow(evaluate(P,y,k),d)
            checks+=2
            inseparable+=2*(e>1)
    return checks,inseparable,ker_points


def col_height(X):
    return sum(max(a)-min(a) for a in tr(X))


def sample_width():
    rng=Random(951)
    B=((5,1),(1,5))
    C=((1,0),(0,1))
    for _ in range(5):
        C=mat(C,B)
    rows=0
    rams=set()
    directions=set(product(range(-9,10),repeat=2))|{(1,1-3**i) for i in range(1,5)}
    for a,b in sorted(directions):
        if gcd(a,b)!=1:
            continue
        u=(a,b)
        v=vec(tr(C),u)
        d=gcd(*v)
        e=1
        while (d//e)%3==0:
            e*=3
        assert e<=3**5
        assert col_height(((0,0),v))>=2*e*col_height(((0,0),u))
        rams.add(e)
        rows+=1
    assert rams=={1,3,9,27,81,243}
    panels=0
    B=((3,2),(4,7))
    for _ in range(50):
        A=[(rng.randrange(-4,7),rng.randrange(-5,7)) for _ in range(5)]
        C=[(rng.randrange(-5,4),rng.randrange(-6,2)) for _ in range(6)]
        D=[(x+u,y+v) for (x,y),(u,v) in product(A,C)]
        assert col_height(D)==col_height(A)+col_height(C)
        assert col_height([vec(tr(B),z) for z in D])==(
            col_height([vec(tr(B),z) for z in A])+col_height([vec(tr(B),z) for z in C]))
        panels+=1
    return rows,len(rams),panels


if __name__=="__main__":
    print("Laurent norm and push-pull tests / inseparable tests / explicit kernel points:",*toric_norms())
    print("Primitive binomial pullbacks / ramification levels / Minkowski width panels:",*sample_width())
