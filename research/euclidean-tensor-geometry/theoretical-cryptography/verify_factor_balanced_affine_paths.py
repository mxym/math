#!/usr/bin/env python3
"""Exact checks of the balanced affine-path receiver."""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod
from random import Random

if not __debug__:
    raise RuntimeError("run without -O")

def parity(x):
    return x.bit_count()&1

def gray_xor(S,x):
    z=0
    for i,s in enumerate(S):
        if (x>>i)&1: z^=s
    return z

def rnk(rows):
    B={}
    for a in rows:
        while a:
            j=a.bit_length()-1
            if j not in B:
                B[j]=a
                break
            a^=B[j]
    return len(B)

def mul(a,b):
    x,y=a; w,z=b
    return x*w-y*z,x*z+y*w

def add(a,b):
    return a[0]+b[0],a[1]+b[1]

def ipow(t):
    return ((1,0),(0,1),(-1,0),(0,-1))[t%4]

def direct(G,n,start,out):
    cur={start:(F(1),F(0))}
    for x,z,h,c,s in G:
        nxt={}
        for a,w in cur.items():
            nxt[a]=add(nxt.get(a,(0,0)),mul(w,(c,0)))
            b=a^x
            p=h+1+2*parity(a&z)
            nxt[b]=add(nxt.get(b,(0,0)),mul(w,mul(ipow(p),(s,0))))
        cur=nxt
    return cur.get(out,(0,0))

def weight(G,y):
    return prod(abs(s if (y>>j)&1 else c) for j,(_,_,_,c,s) in enumerate(G))

def phase(G,start,y):
    l=q=0
    for j,(x,z,h,c,s) in enumerate(G):
        l+=2*(c<0)
        if (y>>j)&1:
            l+=h+1+2*((c<0)^(s<0))
            q^=parity(start&z)
        if (y>>j)&1:
            start^=x
    return (l+2*q)%4

def substring(v,S):
    return sum(((v>>i)&1)<<j for j,i in enumerate(S))

def pack(K,m):
    d=len(K).bit_length()-1
    assert 1<<d==len(K)
    if 2*d>m: return None
    aset=[S for S in combinations(range(m),d) if len({substring(v,S) for v in K})==len(K)]
    for a in aset:
        for b in aset:
            if not set(a)&set(b): return a,b
    return None

def grouping(K,m):
    fix={}
    grp={}
    for i in range(m):
        t=tuple(((u^K[0])>>i)&1 for u in K)
        if not any(t):
            fix[i]=(K[0]>>i)&1
        else:
            grp.setdefault(t,[]).append(i)
    return fix,list(grp.values())

rng=Random(20261129)
cs=[(F(3,5),F(4,5)),(F(4,5),F(3,5)),(F(-3,5),F(4,5)),(F(4,5),F(-3,5))]
tested=packtest=blocks=0
for t in range(260):
    n=rng.randrange(2,5)
    m=rng.randrange(2,9)
    G=[]
    if t%3==0:
        # Inject copies/literal aliases among nonzero X columns.
        xs=[1<<(i%(m//2)) for i in range(m//2)]*2
        if m%2: xs+=[rng.randrange(1<<n)]
        xs=[x&((1<<n)-1) for x in xs]
    else:
        xs=[rng.randrange(1<<n) for _ in range(m)]
    for x in xs:
        z=rng.randrange(1<<n)
        h=parity(x&z)+2*rng.randrange(2)
        G.append((x,z,h,*rng.choice(cs)))
    start,end=rng.randrange(1<<n),rng.choice((0,rng.randrange(1<<n)))
    K=[y for y in range(1<<m) if gray_xor(xs,y)==start^end]
    D=direct(G,n,start,end)
    T=(0,0)
    for y in K:
        T=add(T,mul((weight(G,y),0),ipow(phase(G,start,y))))
    assert T==D
    tested+=1
    if not K: continue
    f,groups=grouping(K,m)
    for S in groups:
        C={substring(y,S) for y in K}
        assert len(C)==2 and min(C)^max(C)==(1<<len(S))-1
        cst=sum(prod(abs(G[j][-1] if (a>>k)&1 else G[j][-2])
                     for k,j in enumerate(S)) for a in C)
        if len(S)>=2:
            assert cst<=F(4,5)**(len(S)-2)
        blocks+=1
    cand=pack(K,m)
    if cand:
        I,J=cand
        W=lambda y: prod(G[j][-1 if (y>>j)&1 else -2]**2 for j in I)
        assert sum(W(y) for y in K)==1
        assert sum(weight(G,y)**2/W(y) for y in K)<=1
        assert sum(weight(G,y) for y in K)<=1
        packtest+=1

def quad(rows,b,s,x):
    return s ^ parity(b&x) ^ (sum(parity(x & row & ((1<<j)-1))
                                      for j,row in enumerate(rows) if (x>>j)&1)&1)

def low(rows,b,s,D,dist):
    n=len(rows)
    # Select a row-space basis and quotient representatives by independent
    # brute-force enumeration, unrelated to the bit-exact amplitude paths above.
    A=[]
    for row in rows:
        if rnk(A+[row])>len(A): A.append(row)
    labels=lambda x: sum(parity(x&row)<<j for j,row in enumerate(A))
    R=[x for x in range(1<<n) if not labels(x)]
    L=next(z for z in range(1<<n) if all(parity(z&x)==quad(rows,b,s,x)^s for x in R))
    qv={}
    for x in range(1<<n):
        y=labels(x); val=(-1)**(quad(rows,b,s,x)^parity(L&x))
        assert y not in qv or qv[y]==val
        qv[y]=val
    ans=0
    for j in range(len(qv)):
        f=F(sum(v*(-1)**parity(j&y) for y,v in qv.items()),len(qv))
        a=L^gray_xor(A,j)
        factor=prod(sum(w*(-1)**parity(x&substring(a,S)) for x,w in enumerate(P))
                    for S,P in zip(D,dist))
        ans+=f*factor
    return ans

moments=0
for t in range(180):
    dims=[rng.randrange(1,4) for _ in range(1+t%3)]
    n=sum(dims)
    if n>7: continue
    D=[]
    i=0
    for d in dims:
        D.append(tuple(range(i,i+d)))
        i+=d
    dist=[]
    for d in dims:
        p=[rng.randrange(1,8) for _ in range(1<<d)]
        W=sum(p); dist.append([F(v,W) for v in p])
    alpha=min(len(P)*min(P) for P in dist)
    rows=[0]*n
    for j in range(n):
        for k in range(j):
            if rng.randrange(2):
                rows[j]|=1<<k
                rows[k]|=1<<j
    b,s=rng.randrange(1<<n),rng.randrange(2)
    a=sum((-1)**quad(rows,b,s,x)*prod(P[substring(x,S)] for S,P in zip(D,dist))
          for x in range(1<<n))
    assert low(rows,b,s,D,dist)==a
    # Check the stronger random-restriction rank moment with exact rationals.
    moment=0
    for z in range(1<<len(D)):
        inds=[j for k,S in enumerate(D) if z>>k&1 for j in S]
        r=rnk([substring(rows[i],inds) for i in inds])
        assert r%2==0
        moment+=alpha**z.bit_count()*(1-alpha)**(len(D)-z.bit_count())/2**(r//2)
    bound=(1-alpha*alpha/2)**((rnk(rows)+2*max(dims)-1)//(2*max(dims)))
    assert abs(a)<=moment<=bound
    moments+=1

gaps=0
for n in range(2,9):
    c,s=F(4,5),F(3,5)
    G=[(1<<i,0,0,c,s) for i in range(n)]
    G += [(1<<i,((1<<n)-2) if i==0 else 0,0,c,-s) for i in range(n)]
    assert direct(G,n,0,0)==(c*c+s*s*(c*c-s*s)**(n-1),0)
    gaps+=1
print("PASS",tested,"direct/affine amplitudes,",blocks,"projected classes,",
      packtest,"two-base variance checks,",moments,"product-block moments and",gaps,"gap families")
