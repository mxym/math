#!/usr/bin/env python3
"""Exact mixed loop transfers, lattice Fourier coefficient gluing, and Gram rank."""
from fractions import Fraction as F
from itertools import product
from math import comb


I=((1,0,0),(0,1,0),(0,0,1))
A=((1,1,0),(0,1,0),(0,0,1))
B=((1,0,0),(0,1,1),(0,0,1))
MINUS=tuple(tuple(-a for a in r) for r in I)


def mm(A,B):
    return tuple(tuple(sum(a*b for a,b in zip(row,col)) for col in zip(*B)) for row in A)


def mv(A,x):
    return tuple(sum(a*b for a,b in zip(row,x)) for row in A)


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def pow_shear(U,h):
    return tuple(tuple(I[i][j]+h*(U[i][j]-I[i][j]) for j in range(3)) for i in range(3))


def det(M):
    return sum(M[0][j]*(M[1][(j+1)%3]*M[2][(j+2)%3]-M[1][(j+2)%3]*M[2][(j+1)%3])
               for j in range(3))


def tails(seq):
    out=[I]
    for U in seq[::-1]:
        out.append(mm(out[-1],U))
    return out[::-1]


def phases_suite():
    splitcases=phasechecks=nearchecks=0
    # Interleaved directions, with bounded signed connectors. The phase-loop
    # blocks are raw unipotent and the connectors are lattice automorphisms.
    for r, signs in product((5,12,30,65),(False,True)):
        C=MINUS if signs else I
        frames=[(B,r),(C,1),(A,r),(C,1),(B,r),(C,1),(A,r),(C,1)]
        seq=[U for U,h in frames for _ in range(h)]
        past=tails(seq)
        total=len(seq)
        E=tuple(zip(*I))
        start=0
        gram=[[F(0) for j in range(3)] for i in range(3)]
        for U,h in frames:
            for k in range(h):
                index=start+k+1
                T=past[index]
                P=past[start+h]
                assert T==mm(P,pow_shear(U,h-k-1)) or h==1
                for e in E:
                    w=mv(T,e)
                    scaled=[F(a,total**(2-i)) for i,a in enumerate(w)]
                    for i,j in product(range(3),repeat=2):
                        gram[i][j]+=scaled[i]*scaled[j]/total
                    # Glue an arbitrary fixed exact dual integer part across
                    # the whole segmented schedule, not one independent phase.
                    p0=(7,-11,5)
                    small=(F(1,total**3),F(-1,total**2),F(1,total))
                    q=tuple(a+b for a,b in zip(p0,small))
                    raw=dot(q,w)
                    y=dot(small,w)
                    assert raw-y==dot(p0,w)
                    assert abs(y)<F(1,2)
                    assert raw-round(raw)==y
                    phasechecks+=1
                    if h>1:
                        v0=mv(P,e)
                        v1=mv(P,tuple(a-b for a,b in zip(mv(U,e),e)))
                        j=h-k-1
                        assert raw==dot(q,v0)+j*dot(q,v1)
                        assert y==dot(small,v0)+j*dot(small,v1)
                        nearchecks+=1
            start+=h
        # Moment after the B-A-B-A timetable has a genuine three-grade span.
        assert gram[0][0]>0 and det(gram)>F(1,10**9)
        splitcases+=1
    return splitcases,phasechecks,nearchecks


print("segmented schedules, exact shared-lattice phases, binomial transfer checks:",*phases_suite())
