#!/usr/bin/env python3
"""Exact finite tests of residue-normal lifting and subspace type counts."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product


def span(xs):
    U={0}
    for x in xs:
        if x not in U:
            U|={x^y for y in U}
    return frozenset(U)


def dim(U):
    return len(U).bit_length()-1


@lru_cache(None)
def spaces(t):
    todo=[frozenset({0})]
    seen=set(todo)
    for U in todo:
        for x in range(1<<t):
            if x not in U:
                V=U|{x^y for y in U}
                if V not in seen:
                    todo.append(V)
                    seen.add(V)
    return todo


def tensor(x,z,t):
    return sum(z<<(i*t) for i in range(x.bit_length()) if x>>i&1)


def J(t,d):
    a=1
    for i in range(t):
        a*=2**d-2**i
    return a


def subspace_types():
    U=((0,1,2,3),(0,1,4,5),(0,2,4,6))
    ts=ls=0
    for t in (1,2):
        for L in product(spaces(t),repeat=3):
            P=span(tensor(u,z,t) for V,C in zip(U,L) for u in V for z in C)
            score=sum(map(dim,L))
            assert dim(P)>=score
            assert (dim(P)==score)==(L[0]==L[1]==L[2])
            ts+=1
        for S in spaces(3*t):
            L=[frozenset(z for z in range(1<<t)
                         if all(tensor(u,z,t) in S for u in V)) for V in U]
            assert dim(S)>=sum(map(dim,L))
            if dim(S)==sum(map(dim,L)):
                assert L[0]==L[1]==L[2]
                assert S==span(tensor(u,z,t) for u in (1,2,4) for z in L[0])
            ls+=1
    for t in (1,2,3):
        predicted=F()
        for L in product(spaces(t),repeat=3):
            if dim(span(z for C in L for z in C))!=t:
                continue
            P=span(tensor(u,z,t) for V,C in zip(U,L) for u in V for z in C)
            p=F(1,2**dim(P))
            for C in L:
                p*=J(dim(C),1)
            predicted+=p
        brute=F(sum(J(t,3-dim(span(cols))) for cols in product(*U)),64)
        assert brute==predicted
    return ts,ls,3


class Zmod:
    def __init__(self,q):
        self.mod=q
        self.ideal=tuple(range(0,q,2))
    def add(self,a,b):
        return (a+b)%self.mod
    def neg(self,x):
        return (-x)%self.mod
    def mul(self,a,b):
        return (a*b)%self.mod
    def inv(self,x):
        return pow(x,-1,self.mod)


class DualXY:
    # F2[x,y]/(x^2,y^2), coefficient mask 1,x,y,xy.
    ideal=tuple(range(0,16,2))
    def add(self,a,b):
        return a^b
    def neg(self,x):
        return x
    def mul(self,a,b):
        c=0
        for i in range(4):
            for j in range(4):
                if not (i&j) and a>>i&1 and b>>j&1:
                    c^=1<<(i|j)
        return c
    def inv(self,x):
        assert x&1
        z=next(y for y in range(16) if self.mul(x,y)==1)
        return z


def principal_lifts(R):
    count=Counter()
    nontrivial=0
    for u,v,w in product(R.ideal,repeat=3):
        top=R.add(1,u)
        cc=R.mul(R.mul(v,w),R.inv(top))
        S=R.add(u,R.neg(cc))
        count[S]+=1
        nontrivial+=(S!=u)
    assert set(count)==set(R.ideal)
    assert set(count.values())=={len(R.ideal)**2}
    assert nontrivial>0
    return sum(count.values()),nontrivial


def repeated_lifts(R):
    # Same four parameters used in pivot row/column and residual entries.
    count=Counter()
    nontrivial=0
    for a,b,c,d in product(R.ideal,repeat=4):
        B=(b,d)
        C=(c,R.add(a,b))
        inv=R.inv(R.add(1,d))
        rest=(a,b,c,d)
        schur=tuple(R.add(rest[2*i+j],R.neg(R.mul(R.mul(C[i],inv),B[j])))
                    for i in range(2) for j in range(2))
        count[schur]+=1
        nontrivial+=(rest!=schur)
    assert len(count)==len(R.ideal)**4 and set(count.values())=={1}
    assert nontrivial>0
    return sum(count.values()),nontrivial


def deficient_first_layer():
    R=DualXY()
    # D has only two first-layer directions; the bottom-right is a cross product.
    A=Counter((u&7, v&7, 0, R.mul(u,v)&7) for u,v in product(R.ideal,repeat=2))
    assert len(A)==16 and set(A.values())=={4}
    assert F(1)-F(len(A),4**4)==F(15,16)
    E=Counter(R.mul(x,x) for x in range(16))
    assert E=={0:8,1:8}
    return sum(A.values())


def bilinear_tangent():
    # Full row map L:F2^3 -> F2^2, full column map T:F2^2 -> F2^3.
    L=(5,6)
    T=(3,6)
    histogram=Counter()
    for cols in product(range(8),repeat=3):
        answer=[]
        for t in T:
            z=0
            for i,c in enumerate(cols):
                if t>>i&1:
                    z^=c
            answer.extend((z&l).bit_count()&1 for l in L)
        histogram[tuple(answer)]+=1
    assert len(histogram)==16 and set(histogram.values())=={32}
    return sum(histogram.values())


if __name__=="__main__":
    print("subspace tensor / left / right repeat identities:",subspace_types())
    print("Schur output lift counts:",
          [principal_lifts(R) for R in (Zmod(8),Zmod(16),DualXY())])
    print("reused polynomial lift counts:",
          [repeated_lifts(R) for R in (Zmod(8),DualXY())])
    print("nonsurjective layer / onto bilinear tangent:",deficient_first_layer(),bilinear_tangent())
