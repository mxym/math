#!/usr/bin/env python3
"""Exact verification of signed sparse recovery from polynomial jets."""
from fractions import Fraction
from math import comb
from random import Random

rng=Random(219873)

def rank(A):
    A=[list(map(Fraction,row)) for row in A]
    if not A:return 0
    n=len(A);m=len(A[0]);r=0
    for j in range(m):
        p=next((k for k in range(r,n) if A[k][j]),None)
        if p is None:continue
        A[p],A[r]=A[r],A[p]
        z=A[r][j]
        A[r]=[c/z for c in A[r]]
        for k in range(r+1,n):
            z=A[k][j]
            if z:A[k]=[c-z*d for c,d in zip(A[k],A[r])]
        r+=1
    return r

def solve(A,b):
    n=len(b)
    A=[list(map(Fraction,row+[v])) for row,v in zip(A,b)]
    for j in range(n):
        p=next(k for k in range(j,n) if A[k][j])
        A[p],A[j]=A[j],A[p]
        q=A[j][j]
        A[j]=[x/q for x in A[j]]
        for k in range(n):
            if k==j:continue
            q=A[k][j]
            if q:A[k]=[x-q*y for x,y in zip(A[k],A[j])]
    return [row[-1] for row in A]

def ev(a,z):
    u=0
    for c in reversed(a): u=u*z+c
    return u

def reconstruct(jets,s,D):
    # Polynomial q^j in the basis of binomial polynomials binom(q,k):
    # take iterated forward differences at zero.
    mu=[]
    for j in range(2*s):
        vals=[q**j for q in range(j+1)]
        v=0
        for z in jets[:j+1]:
            v+=z*vals[0]
            vals=[b-a for a,b in zip(vals,vals[1:])]
        mu.append(v)
    t=rank([[mu[i+j] for j in range(s)] for i in range(s)])
    if not t:
        assert not any(mu)
        return {}
    a=solve([[mu[i+j] for j in range(t)] for i in range(t)],
            [-mu[i+t] for i in range(t)])+[1]
    roots=[i for i in range(D+1) if not ev(a,i)]
    assert len(roots)==t
    w=solve([[i**j for i in roots] for j in range(t)],mu[:t])
    assert all(v.denominator==1 and v for v in w)
    assert all(sum(v*i**j for i,v in zip(roots,w))==mu[j] for j in range(2*s))
    return dict(zip(roots,map(int,w)))

def jets(a,s):
    return [sum(v*comb(k,i) for k,v in a.items() if k>=i) for i in range(2*s)]

z=0;cancel=0;negative=0
for s in range(1,8):
    for t in range(s+1):
        for _ in range(11):
            D=20+3*s
            ex=rng.sample(range(D+1),t)
            a={k:(-1)**rng.randrange(2)*(rng.randrange(1,1000)+(_%4)*(1<<111)) for k in ex}
            if t>=2 and _%3==0:
                value=-sum(a[k] for k in ex[:-1])
                if value:a[ex[-1]]=value
            mom=jets(a,s)
            assert reconstruct(mom,s,D)==a
            cancel+=bool(t and mom[0]==0)
            negative+=any(v<0 for v in a.values())
            z+=1
for s in range(1,101):
    d=2*s-1
    a={i:comb(d,i) for i in range(0,d+1,2)}
    b={i:comb(d,i) for i in range(1,d+1,2)}
    assert len(a)==len(b)==s and jets(a,s)[:-1]==jets(b,s)[:-1]
    assert jets(a,s)[-1]!=jets(b,s)[-1]
print(f"Signed jet recovery={z}; zero-sum nonempty={cancel}; panels with negative weights={negative}; sharp lost-moment pairs=100")
