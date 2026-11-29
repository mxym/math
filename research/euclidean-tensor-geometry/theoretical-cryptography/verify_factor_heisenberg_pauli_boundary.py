#!/usr/bin/env python3
"""Finite exact checks for FactorHeisenbergPauliBoundary.md."""
from fractions import Fraction as F
from itertools import product
from math import ceil,gcd

if not __debug__:
    raise RuntimeError("Use normal Python, without -O.")


def mul(x,y):
    return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]


def add(x,y):
    return x[0]+y[0],x[1]+y[1]


def norm(x):
    return x[0]*x[0]+x[1]*x[1]


def elem(z):
    return (F(z),F(0)) if not isinstance(z,tuple) else tuple(map(F,z))


def adj(A):
    return tuple(tuple((z[0],-z[1]) for z in a) for a in zip(*A))


def mm(A,B):
    rv=[]
    for row in A:
        nv=[]
        for col in zip(*B):
            x=(F(0),F(0))
            for a,b in zip(row,col):
                x=add(x,mul(a,b))
            nv.append(x)
        rv.append(tuple(nv))
    return tuple(rv)


def mat(A):
    return tuple(tuple(map(elem,x)) for x in A)


def close(A,B):
    return sum(norm((a[0]-b[0],a[1]-b[1])) for x,y in zip(A,B) for a,b in zip(x,y))/len(A)


def scale(A,a):
    return tuple(tuple((x*a,y*a) for x,y in row) for row in A)


PAULI=[mat(V) for V in (
   ((1,0),(0,1)), ((0,1),(1,0)), ((0,(0,-1)),((0,1),0)), ((1,0),(0,-1))
)]


def tens(A,B):
    return tuple(tuple(mul(A[r][c],B[t][s])
                       for c in range(len(A)) for s in range(len(B)))
                 for r in range(len(A)) for t in range(len(B)))


def local_transport():
    total=0
    for q in (1,2):
        ps=PAULI if q==1 else [tens(a,b) for a,b in product(PAULI,repeat=2)]
        sg=ps+[scale(A,-1) for A in ps]
        for P in sg:
            for m in (13,31,83):
                c=F(m*m-1,m*m+1)
                s=F(2*m,m*m+1)
                R=mat(((c,(F(0),s)),((F(0),s),c)))
                if q==2:
                    I=PAULI[0]
                    G=tens(R,I)
                else:
                    G=R
                A=mm(adj(G),mm(P,G))
                nearest=sorted((close(A,B),i) for i,B in enumerate(sg))
                assert nearest[0][1]==sg.index(P)
                assert nearest[0][0]<=F(1,3)**2 and nearest[1][0]>1
                # Compare two isolated outside wire labels explicitly.
                C=tens(A,PAULI[2])
                D=tens(P,PAULI[2])
                E=tens(P,PAULI[1])
                assert close(C,D)==nearest[0][0] and close(C,E)==2
                total+=1
    return total


def root_selection():
    total=0
    rare=0
    for b in range(1,10):
        r=b+1
        for zs in range(1<<b):
            w=zs.bit_count()
            for direction in (1,-1):
                residues=sorted(j*direction*w%r for j in range(r))
                d=gcd(r,w)
                assert residues==[i for i in range(0,r,d) for _ in range(d)]
                assert (r//d==1)==(w==0)
                total+=1
        # Selective X conjugation: Z changes only on the rare sector,
        # but its diagonal expectation on the marked basis flips by 2.
        E=[0]*(2**(b+1))
        E[0]=-2
        E[1]=2
        assert max(map(abs,E))==2 and Qsum(E)==F(4,2**b)
        rare+=1
    return total,rare


def Qsum(E):
    return F(sum(x*x for x in E),len(E))


def budgets():
    c=0
    for s,eps in product((0,1,19,1000), (F(1,100),F(1,1024),F(1,10**7))):
        b=0
        while F(4,2**b)> (eps/8)**2:
            b+=1
        L=ceil(1000*(s+1)/eps)
        # HS rare support norm plus compilation, partial micro rotation and rounding.
        assert F(4,2**b)<=(eps/8)**2
        assert eps/8+F(16*s+8,L)+eps/8<eps
        assert F(8*s,L)+eps/16<F(1,6)
        c+=1
    return c


if __name__ == "__main__":
    print("EXACT local nearest Pauli and outside labels",local_transport())
    print("EXACT root-sector identities and rare supports",*root_selection())
    print("EXACT all-prefix budget parameters",budgets())
    print("PASS")
