#!/usr/bin/env python3
"""Exact independent tests of the open Dicke counter and reduced density co-kernel."""
from math import comb
from fractions import Fraction as F
from itertools import product
from random import Random

if not __debug__:
    raise RuntimeError("Do not run with -O")

Z=(0,0); O=(1,0)
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def neg(a):return (-a[0],-a[1])
def mul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def co(a):return (a[0],-a[1])
def norm(a):return a[0]*a[0]+a[1]*a[1]
def ss(xs):
    s=Z
    for x in xs:s=add(s,x)
    return s
def real(x):assert x[1]==0;return x[0]
def as_basis(i,N):return [O if j==i else Z for j in range(N)]
def cliff(v,word):
    v=list(v)
    for g,j,k in word:
        a,b=1<<j,1<<k
        if g=="C":v=[v[i^(b if i&a else 0)] for i in range(len(v))]
        elif g=="S":v=[(-u[1],u[0]) if i&a else u for i,u in enumerate(v)]
        elif g=="H":
            for i in range(len(v)):
                if not i&a:
                    x,y=v[i],v[i|a];v[i],v[i|a]=add(x,y),add(x,neg(y))
        else:raise ValueError(g)
    return v
def subbits(mask,N):return [x for x in range(N) if x&mask==x]
def counts_at(v,M,N):
    mask=N-1-M;k=M.bit_count()
    W=subbits(mask,N); U=subbits(M,N)
    return [[ss(v[y|w] for y in U if y.bit_count()==a) for w in W] for a in range(k+1)]
def rho(v,S):
    N=len(v); A,B=subbits(S,N),subbits(N-1-S,N)
    return [[ss(mul(v[a|b],co(v[c|b])) for b in B) for c in A] for a in A]

rng=Random(65031361)
cases=pairs=complex_entries=prefixes=screened=0
for trial in range(36):
    m=4;na=trial%2;N=1<<(m+na)
    left=[(rng.randrange(-2,3),rng.randrange(-2,3)) for j in range(4)]
    right=[(rng.randrange(-2,3),rng.randrange(-2,3)) for j in range(4)]
    if trial%6==0:
        # High output entanglement ensures some genuine zero screens.
        left=[O,Z,Z,Z];right=[O,Z,Z,Z]
        gates=[("H",0,0),("H",1,0),("C",0,2),("C",1,3),("S",1,1)]
        M=3
    else:
        gates=[]
        for _ in range(4*m):
            j=rng.randrange(m+na); k=(j+rng.randrange(1,m+na))%(m+na)
            gates.append((rng.choice("HCS"),j,k))
        M=(0 if trial%7==1 else N-1 if trial%7==2 else rng.randrange(1,N-1))
    input_data=[mul(u,v) for v in right for u in left]+[Z]*(N-(1<<m))
    v=cliff(input_data,gates);vnorm=sum(map(norm,v))
    wlist=subbits(N-1-M,N); ylist=subbits(M,N); k=M.bit_count()
    order=[j for j in range(m+na) if M>>j&1];rng.shuffle(order)
    counter=[]
    for y in ylist:
        a=0
        for j in order:a+=(y>>j)&1
        counter.append(a)
    D=counts_at(v,M,N)
    direct=[[ss(mul(x,co(y)) for x,y in zip(A,B)) for B in D] for A in D]
    V=[cliff(as_basis(x,N),gates) for x in range(1<<m)]

    # An independent exact port factorization into right coordinate vectors,
    # not a call to the scalable stabilizer Schmidt code.
    idx=list(product(range(4),wlist))
    left_open=[[Z for j in idx] for a in range(k+1)]
    for y,a in zip(ylist,counter):
        for j,(xj,w) in enumerate(idx):
            t=ss(mul(left[xi],V[xi|(xj<<2)][y|w]) for xi in range(4))
            left_open[a][j]=add(left_open[a][j],t)
    right_co=[[mul(right[xj],co(right[xl])) if w==wl else Z for xl,wl in idx]
              for xj,w in idx]
    oracle=[[ss(mul(mul(A[j],co(B[l])),right_co[j][l]) for j,l in
                product(range(len(idx)),repeat=2)) for B in left_open] for A in left_open]
    assert oracle==direct
    for a,b in product(range(k+1),repeat=2):
        assert direct[a][b]==co(direct[b][a])
        assert norm(direct[a][b])<=real(direct[a][a])*real(direct[b][b])
        pairs+=1
        complex_entries+=bool(direct[a][b][1])
    trace=sum(F(real(direct[a][a]),vnorm*comb(k,a)) for a in range(k+1))
    assert 0<=trace<=1
    S=0
    for j in order:
        S|=1<<j
        R=rho(v,S); pi=F(sum(norm(z) for row in R for z in row),vnorm**2)
        upper2=(S.bit_count()+1)*pi
        assert trace**2<=upper2
        eps=F(9,10)
        if upper2<=eps*eps:
            assert trace<=eps # PSD => exact trace-norm error of the all-zero matrix.
            screened+=1
        prefixes+=1
    cases+=1

assert cases==36 and complex_entries>25 and screened>0
print("PASS open counters / entries / genuinely complex / all prefixes / nonzero screens:",
       cases,pairs,complex_entries,prefixes,screened)
