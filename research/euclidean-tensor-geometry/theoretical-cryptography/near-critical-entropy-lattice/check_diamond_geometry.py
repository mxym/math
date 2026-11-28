#!/usr/bin/env python3
"""Exact rational checks of the local diamond and sparse common-basis extraction."""
from fractions import Fraction as F
from itertools import product
from random import Random

def reduction(rows,n):
    rows=[list(map(F,r)) for r in rows]
    pivots=[]
    for j in range(n):
        root=len(pivots)
        i=next((r for r in range(root,len(rows)) if rows[r][j]),None)
        if i is None:
            continue
        rows[root],rows[i]=rows[i],rows[root]
        d=rows[root][j]
        rows[root]=[x/d for x in rows[root]]
        for t,r in enumerate(rows):
            if t!=root and r[j]:
                a=r[j]
                rows[t]=[x-a*y for x,y in zip(r,rows[root])]
        pivots.append(j)
    return tuple(tuple(r) for r in rows[:len(pivots)]),pivots

def space(rows,n):
    return reduction(rows,n)[0]
def orth(rows,n):
    rr,pivots=reduction(rows,n)
    basis=[]
    for j in range(n):
        if j in pivots:
            continue
        x=[F(0)]*n;x[j]=F(1)
        for row,i in zip(rr,pivots):
            x[i]=-row[j]
        basis.append(tuple(x))
    return space(basis,n)
def meet(x,y,n):
    return orth(orth(x,n)+orth(y,n),n)
def contained(x,y,n):
    return space(x+y,n)==y

def chart(gen,d):
    top=space(sum(gen,()),d)
    W=()
    original=()
    output={}
    while W!=top:
        H=top
        aa=[]
        for j,L in enumerate(gen):
            V=meet(H,L,d)
            if not contained(V,W,d):
                H=V
                aa.append(j)
        sig=frozenset(aa)
        local=()
        for r in H:
            if space(original+local+(r,),d)!=space(original+local,d):
                local+=(r,)
        assert local and sig not in output
        output[sig]=local
        original+=local
        W=space(original,d)
    return output

rng=Random(30914)
triples=fail=zeroes=0
for n in range(2,7):
    for trial in range(24):
        xx=[]
        for r in range(3):
            if trial%4==0:
                xx.append(space([tuple(int(i==j) for i in range(n))
                                 for j in range(n) if rng.randrange(2)],n))
            else:
                xx.append(space([tuple(rng.randrange(-2,3) for _ in range(n))
                                  for _ in range(rng.randrange(n+1))],n))
        V1,V2,V3=xx
        T=space(meet(V1,V2,n)+meet(V1,V3,n)+meet(V2,V3,n),n)
        A=[]
        defect=False
        for i in range(3):
            x,y,z=xx[i],xx[(i+1)%3],xx[(i+2)%3]
            a=meet(x,space(y+z,n),n)
            A.append(space(a+T,n))
            defect|=a!=space(meet(x,y,n)+meet(x,z,n),n)
        assert defect==(A[0]!=T)
        joins=[]
        for i,j in ((0,1),(1,2),(2,0)):
            assert meet(A[i],A[j],n)==T
            joins.append(space(A[i]+A[j],n))
        assert joins[0]==joins[1]==joins[2]
        triples+=1
        fail+=defect
        zeroes+=len(T)==0

charts=blocks=spans=0
for n in range(2,9):
    for trial in range(6):
        s=rng.randrange(n,2*n+2)
        basis=[tuple(0 if j<i else 1 if j==i else rng.randrange(-4,5)
                     for j in range(n)) for i in range(n)]
        sig=[frozenset(j for j in range(s) if rng.randrange(3)==0) for i in range(n)]
        gen=[space([b for b,c in zip(basis,sig) if j in c],n) for j in range(s)]
        output=chart(tuple(gen),n)
        expected={c:sig.count(c) for c in set(sig) if c}
        assert {c:len(v) for c,v in output.items()}==expected
        for j,g in enumerate(gen):
            assert space(sum((v for c,v in output.items() if j in c),()),n)==g
            spans+=1
        charts+=1
        blocks+=len(output)
print("triples / diamond failures / zero bases; charts / blocks / verified spans:",
      triples,fail,zeroes,charts,blocks,spans)
