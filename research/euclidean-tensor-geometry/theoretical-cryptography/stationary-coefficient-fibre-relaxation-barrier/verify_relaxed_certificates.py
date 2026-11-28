#!/usr/bin/env python3
"""Check fractional and signed certificates against the full scalar output."""
from collections import defaultdict
from fractions import Fraction
from itertools import product
from random import Random

M,H,V=26,21,23
T=tuple(product(range(3),range(3),range(2),range(2)))

def d(f,q):
    return 3+2*(3*f+q)

def literal(q,v):
    return (0,v,1-v)[q]

def stencil(tile):
    f,q,v,l=tile
    r=l|literal(q,v)
    a=v if f!=0 else 0
    b=v if f!=2 else 0
    shape={(0,0),(1,0),(d(f,q),0)}
    if l:shape.add((H,0))
    if not r:shape.add((H+M,0))
    if a:shape.add((V,0))
    if not b:shape.add((V,1))
    return frozenset(shape)

def apply(u):
    acc=defaultdict(Fraction)
    for ((x,y), t), z in u.items():
        for a,b in stencil(t):
            acc[x+a,y+b]+=z
    return {i:z for i,z in acc.items() if z}

def target(rows):
    out={}
    n,m=len(rows[0]),len(rows)
    for j,row in enumerate(rows):
        flag=0 if j==0 else 2 if j==m-1 else 1
        for i,q in enumerate(row):
            for h in [0,1,d(flag,q),*([H] if i else []),*([V] if j else [])]:
                out[M*i+h,j]=1
    for i in range(n):out[M*i+V,m]=1
    return out

def profile(j,flag,row,bits):
    l=0
    for i,(q,v) in enumerate(zip(row,bits)):
        yield ((M*i,j),(flag,q,v,l))
        l|=literal(q,v)
    assert l

def verify_certificates(rows):
    Z=defaultdict(Fraction); R=defaultdict(Fraction)
    n,m=len(rows[0]),len(rows)
    for j,row in enumerate(rows):
        present=[i for i,q in enumerate(row) if q]
        assert len(present)==3
        i,k=present[:2]
        flag=0 if j==0 else 2 if j==m-1 else 1
        x=[0]*n
        x[i]=1 if row[i]==1 else 0
        x[k]=1 if row[k]==2 else 0
        for bits in (x,[1-z for z in x]):
            for p in profile(j,flag,row,bits):R[p]+=Fraction(1,2)
        if 2 in row:
            for p in profile(j,flag,row,[0]*n):Z[p]+=1
        else:
            for ids, s in [({i},1),({k},1),({i,k},-1)]:
                for p in profile(j,flag,row,[int(v in ids) for v in range(n)]):Z[p]+=s
    assert all(v in (-1,0,1) for v in Z.values())
    assert all(v in (0,Fraction(1,2),1) for v in R.values())
    assert all(t in T and 0<=x<M*n and 0<=y<m for D in (Z,R) for (x,y),t in D)
    assert apply(Z)==target(rows)==apply(R)

def main():
    S={0,1,*range(3,24,2)}
    assert {i for i in range(M) if i in S and (i+1)%M in S}=={0}
    P=set(map(stencil,T))
    assert len(P)==36 and all(3<=len(s)<=7 for s in P)
    allrows=tuple(product((1,2),repeat=3))
    cases=list(product(allrows,repeat=2))+[tuple(allrows)]
    rng=Random(9)
    for _ in range(40):
        n,m=rng.randrange(3,8),rng.randrange(2,7)
        rows=[]
        for j in range(m):
            row=[0]*n
            for i in rng.sample(range(n),3):row[i]=rng.choice((1,2))
            rows.append(row)
        cases.append(rows)
    for rows in cases:verify_certificates(rows)
    assert not any(all(any(literal(q,v) for q,v in zip(row,x)) for row in allrows)
                   for x in product(range(2),repeat=3))
    print(len(P),"distinct sparse stencils;",len(cases),"exact signed and half-integral certificates, includes unsatisfiable target PASS")

if __name__=="__main__":main()
