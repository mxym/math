#!/usr/bin/env python3
"""Independent formal substitution, origin and variable-ramification tests."""
from collections import defaultdict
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


S=14
ONE={(0,0):1}


def mul(A,B,p,cap=S):
    C=defaultdict(int)
    for (i,j),a in A.items():
        for (u,v),b in B.items():
            if i+j+u+v<cap:
                C[i+u,j+v]+=a*b
    return {e:z%p for e,z in C.items() if z%p}


def add(A,B,p,c=1):
    C=defaultdict(int,A)
    for e,z in B.items():
        C[e]+=c*z
    return {e:z%p for e,z in C.items() if z%p}


def inverse(A,p):
    assert A.get((0,0),0)==1
    B=add(ONE,A,p,-1)
    C=ONE;V=ONE
    for _ in range(1,S):
        V=mul(V,B,p)
        if not V:
            break
        C=add(C,V,p)
    return C


def power(A,n,p):
    if n<0:
        return power(inverse(A,p),-n,p)
    C=ONE
    while n:
        if n%2:
            C=mul(C,A,p)
        A=mul(A,A,p)
        n//=2
    return C


def productpowers(A,u,p):
    C=ONE
    for t,n in zip(A,u):
        C=mul(C,power(t,n,p),p)
    return C


def sub(A,B,p,cap=S):
    T={}
    for v,z in A.items():
        u=vec(tr(B),v)
        if sum(u)<cap and z%p:
            T[u]=z%p
    return T


def label(U,M,B,p):
    V=[sub(Ui,B,p) for Ui in U]
    return [mul(Ui,inverse(productpowers(V,row,p),p),p) for Ui,row in zip(U,M)]


def formal(A,M,B,p):
    U=[ONE]*len(M)
    k=1
    b=min(map(sum,B))
    while k<S:
        V=[sub(Ui,B,p) for Ui in U]
        U=[mul(Ai,productpowers(V,row,p),p) for Ai,row in zip(A,M)]
        k*=b
    return U


def normalized(P):
    sx=min(a for a,b in P);sy=min(b for a,b in P)
    return {(a-sx,b-sy):c for (a,b),c in P.items()}


def formal_controls():
    X={(1,0):1};Y={(0,1):1}
    matrices=(((2,1),(-1,3)),((0,-1),(2,1)),((1,1),(0,0)),((0,1),(0,0)))
    bases=(((3,2),(4,7)),((5,1),(1,5)),((2,1),(1,3)))
    cases=contacts=0
    for B,M,p in product(bases,matrices,(2,3,5,7)):
        Z=mul(X,Y,p)
        P=add(add(ONE,X,p),Z,p)
        Q=add(add(ONE,Y,p),X,p)
        R=add(add(ONE,Z,p),Y,p,2)
        U=[mul(P,inverse(Q,p),p),mul(R,inverse(P,p),p)]
        A=label(U,M,B,p)
        V=formal(A,M,B,p)
        assert U==V
        Vn=[sub(Ui,B,p) for Ui in V]
        assert [mul(Ai,productpowers(Vn,row,p),p) for Ai,row in zip(A,M)]==U
        for u in product((-2,-1,0,1,2),repeat=2):
            N=tr(M)
            lhs=productpowers(U,u,p)
            rhs=mul(productpowers(A,u,p),sub(productpowers(U,vec(N,u),p),B,p),p)
            assert lhs==rhs
            contacts+=1
        cases+=1
    # A through-origin affine prime can acquire a Laurent-unit representative.
    B=((3,2),(4,7))
    D=add(X,Y,7)
    assert (0,0) not in normalized(D)
    assert normalized(sub(D,B,7))=={(0,0):1,(1,5):1}
    # Unit weight in every positive direction does not alone imply regularity.
    E=add(X,Y,7)
    F0=add(X,Y,7,2)
    assert set(E)==set(F0)
    assert mul(E,sub(F0,B,7),7)!=mul(F0,sub(E,B,7),7)
    return cases,contacts,2


def preimage(P,B,p):
    u,a=P
    v=vec(tr(B),u)
    d=gcd(*v)
    w=tuple(z//d for z in v)
    e=1
    while (d//e)%p==0:
        e*=p
    r=d//e
    assert gcd(a.denominator,p)==1
    a0=F((a.numerator*pow(e,-1,a.denominator))%a.denominator,a.denominator)
    out={}
    for j in range(r):
        x=(a0+j)/r
        if w[0]<0 or (w[0]==0 and w[1]<0):
            out[tuple(-z for z in w),(-x)%1]=e
        else:
            out[w,x%1]=e
    return out


def angular_tests():
    p=3
    B=((5,1),(1,5))
    tests=branches=controls=0
    Ps=[(u,F(r,j)) for u in ((1,1),(1,-1),(1,0),(1,2),(2,1),(3,1))
        for r,j in ((0,1),(1,5),(2,7))]
    for P in Ps:
        V={P:1}
        C=((1,0),(0,1))
        for _ in range(3):
            C=mat(C,B);A={}
            for Q,z in V.items():
                for T,e in preimage(Q,B,p).items():
                    assert T not in A
                    A[T]=z*e
            V=A
            assert V==preimage(P,C,p)
            assert len(set(V.values()))==1
            tests+=1
            branches+=len(V)
    rng=Random(337)
    for q in (2,3,5,7):
        for M in (((1,2),(0,0)),((0,1),(0,0)),((1,0),(1,1)),((0,-3),(1,2))):
            for _ in range(10):
                D=[{P:rng.randrange(q) for P in rng.sample(Ps,4)} for j in M]
                if not any(z for V in D for z in V.values()):
                    D[0][Ps[0]]=1
                R=[defaultdict(int,V) for V in D]
                for j,row in enumerate(M):
                    for i,m in enumerate(row):
                        for P,v in D[i].items():
                            if m and v:
                                for Q,e in preimage(P,B,p).items():
                                    R[j][Q]-=m*v*e
                assert any(z%q for V in R for z in V.values())
                controls+=1
    return tests,branches,controls


if __name__=="__main__":
    print("Normalized formal controls / signed character equalities / centre counterchecks:",*formal_controls())
    print("Iterated binomial pullbacks / explicit branches / modular saturation controls:",*angular_tests())
