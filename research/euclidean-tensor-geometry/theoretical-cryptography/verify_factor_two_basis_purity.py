#!/usr/bin/env python3
"""Exact check of two-basis purity, affine phase, cut nesting, and trellis."""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod
from random import Random

if not __debug__:
    raise RuntimeError("run without -O")

P0=(F(0),F(0))
PI=((F(1),F(0)),(F(0),F(1)),(F(-1),F(0)),(F(0),F(-1)))

def bit(x,i): return (x>>i)&1

def par(x): return x.bit_count()&1

def add(a,b): return a[0]+b[0],a[1]+b[1]

def mul(a,b): return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]

def sc(a,k): return k*a[0],k*a[1]

def cj(a): return a[0],-a[1]

def abs2(a): return a[0]*a[0]+a[1]*a[1]

def app(R,x):
    return sum(par(r&x)<<j for j,r in enumerate(R))

def mask(I):
    return sum(1<<i for i in I)

def extract(R,I,J):
    j=mask(J)
    return [R[i]&j for i in I]

def rank(R):
    D={}
    for r in R:
        while r:
            b=r.bit_length()
            if b not in D:
                D[b]=r
                break
            r^=D[b]
    return len(D)

def lin_comb(S,j):
    r=0
    for i,s in enumerate(S):
        if bit(j,i): r^=s
    return r

def span(R):
    S={0}
    for r in R: S|={x^r for x in S}
    return S

def proj(T,l):
    n=len(T)
    inv={app(T,x):x for x in range(1<<n)}
    assert len(inv)==1<<n
    cols=[inv[app(T,1<<i)&l] for i in range(n)]
    return [sum(bit(c,j)<<i for i,c in enumerate(cols)) for j in range(n)]

def diag_near(P):
    n=len(P)
    I=[];J=[];W=list(range(n))
    while True:
        old=len(I)
        loc=next(((i,j) for i in W for j in W if i!=j
                  and rank(extract(P,I+[i],J+[j]))==old+1),None)
        if loc is None: break
        i,j=loc
        I.append(i);J.append(j)
        W.remove(i);W.remove(j)
    s=mask(J)
    labels=extract(P,I,J)
    D=0
    for i in W:
        w=next(j for j in range(1<<len(I)) if lin_comb(labels,j)==P[i]&s)
        t=bit(lin_comb([P[j] for j in I],w),i)
        D|=(t^bit(P[i],i))<<i
    L=[p^(bit(D,i)<<i) for i,p in enumerate(P)]
    k=rank(L)
    assert k<=5*len(I) and rank(extract(P,I,J))==len(I)
    return len(I),D,L,k

def phase(Q,ell,x):
    return (sum(ell[i] for i in range(len(Q)) if bit(x,i))+
            2*sum(par(x&Q[i]&((1<<i)-1)) for i in range(len(Q)) if bit(x,i)))%4

def purity_state(vec,l):
    n=(len(vec)-1).bit_length()
    r=((1<<n)-1)^l
    reduced={}
    for x,u in enumerate(vec):
        for y,v in enumerate(vec):
            if (x^y)&r: continue
            a,b=x&l,y&l
            reduced[a,b]=add(reduced.get((a,b),P0),mul(u,cj(v)))
    return sum(abs2(z) for z in reduced.values())

def replica(A,P,C):
    n=len(A)
    qs=[2*(a*b)**2 for a,b in A]
    signed=unsigned=0
    tilted={}
    for w in range(1<<n):
        u=app(P,w); v=w^u
        weight=prod(q if bit(u|v,i) else 1-q for i,q in enumerate(qs))
        p=par(u&app(C,v))
        signed+=(-1)**p*weight
        unsigned+=weight
    return signed,unsigned

def replica_sliced(A,P,C,D,L):
    qs=[2*(a*b)**2 for a,b in A]
    n=len(A)
    Z=span([app(L,1<<i) for i in range(n)])
    signed=0
    for z in Z:
        for w in range(1<<n):
            if app(L,w)!=z: continue
            u=(w&D)^z; v=(w&~D)^z
            assert app(P,w)==u and w^u==v
            wt=prod(q if bit(z|w,i) else 1-q for i,q in enumerate(qs))
            signed+=(-1)**par(u&app(C,v))*wt
    return signed

def wfit(T,Q,s):
    n=len(T)
    in_set=s&((1<<n)-1)
    V=[1<<i for i in range(n)]+T
    lam=rank([v for j,v in enumerate(V) if bit(s,j)])
    lam+=rank([v for j,v in enumerate(V) if not bit(s,j)])-n
    gam=rank([a&~in_set for j,a in enumerate(Q) if bit(in_set,j)])
    return lam,gam

def trellis(A,B,T,Q,ell,b,extra,order):
    n=len(A); columns=[app(T,1<<i) for i in range(n)]+[1<<i for i in range(n)]
    states={(0,0,0):PI[0]}
    seen=0; mx=0
    for j in order:
        seen|=1<<j
        rest=span([u for k,u in enumerate(columns) if not bit(seen,k)])
        cp={}
        for (z,v,w),a in states.items():
            for s in (0,1):
                t=z^(columns[j] if s else 0)
                if t^b not in rest: continue
                if j<n:
                    u=(v^(Q[j] if s else 0))&~seen
                    k=w^sum((s*bit(row,j))<<e for e,(row,o,C) in enumerate(extra))
                    vv=mul(sc(a,A[j][s]),PI[(s*(ell[j]+2*bit(v,j)))%4])
                else:
                    u,k,vv=v,w,sc(a,B[j-n][s])
                key=(t,u,k)
                cp[key]=add(cp.get(key,P0),vv)
        states={k:v for k,v in cp.items() if v!=P0}
        z,v=wfit(T,Q,seen)
        assert len(states)<=1<<(z+v+len(extra))
        mx=max(mx,len(states))
    ans=P0
    for (z,v,w),a in states.items():
        assert (z,v)==(b,0)
        ans=add(ans,sc(a,prod(C[bit(w,e)^o] for e,(r,o,C) in enumerate(extra))))
    return ans,mx

rng=Random(20261129)
opts=[(F(3,5),F(4,5)),(F(4,5),F(3,5)),(F(5,13),F(12,13)),(F(12,13),F(5,13))]
ncuts=ntrellis=mxstats=0
for it in range(125):
    n=2+it%5
    while True:
        T=[rng.randrange(1<<n) for _ in range(n)]
        if rank(T)==n: break
    # Cases containing both long triangular and general bidirectional flow.
    if it%4==0:
        T=[(1<<i)|rng.randrange(1<<i) for i in range(n)]
    b=rng.randrange(1<<n)
    A=[rng.choice(opts) for _ in range(n)]
    B=[rng.choice(opts) for _ in range(n)]
    extra=[(rng.randrange(1<<n),rng.randrange(2),rng.choice(opts)) for _ in range(it%3)]
    Q=[0]*n; ell=[rng.randrange(4) for _ in range(n)]
    for i,j in combinations(range(n),2):
        if rng.randrange(3)==0:
            Q[i]|=1<<j
            Q[j]|=1<<i
    C=[r^((e%2)<<j) for j,(r,e) in enumerate(zip(Q,ell))]
    vec=[None]*(1<<n); pv=[None]*(1<<n); ans=P0
    for x in range(1<<n):
        y=app(T,x)^b
        a=prod(w[bit(x,j)] for j,w in enumerate(A))
        vec[y]=sc(PI[phase(Q,ell,x)],a)
        pv[y]=(a,F(0))
        f=prod(w[bit(y,j)] for j,w in enumerate(B))*prod(w[o^par(x&r)] for r,o,w in extra)
        ans=add(ans,sc(vec[y],f))
    qs=[2*(a*b)**2 for a,b in A]
    q0,q1=min(qs),max(qs); t=q1/(1-q1)
    c0=1-(1-q1)*q0*(1-t)
    c1=1-2*q0*q0
    cuts=[]
    witness=[]
    for j in range(n+1):
        l=(1<<j)-1
        P=proj(T,l)
        assert all(app(P,app(P,w))==app(P,w) for w in range(1<<n))
        r,D,L,k=diag_near(P)
        h=rank([a&~D for i,a in enumerate(C) if bit(D,i)])
        z,v=replica(A,P,C)
        assert z==purity_state(vec,l) and v==purity_state(pv,l)
        assert z==replica_sliced(A,P,C,D,L)
        assert v<=c0**r and z<=2**k*c1**h and abs2(ans)**2<=z
        w=D|(l<<n)
        a,g=wfit(T,Q,w)
        assert a<=2*k and g==h
        kmin,sz,s=min((sum(wfit(T,Q,z|(l<<n))),z.bit_count(),z|(l<<n)) for z in range(1<<n))
        assert kmin<=2*k+h
        if cuts:
            assert (cuts[-1]&s)==cuts[-1]
        cuts.append(s); witness.append(kmin)
        ncuts+=1
    assert cuts[0]==0 and cuts[-1]==(1<<(2*n))-1
    order=[]
    for i,j in zip(cuts,cuts[1:]):
        order += [k for k in range(2*n) if bit(i^j,k)]
    assert len(order)==2*n and len(set(order))==2*n
    out,ms=trellis(A,B,T,Q,ell,b,extra,order)
    assert ans==out
    ntrellis+=1
    mxstats+=ms
for n in range(4,14,2):
    U=(1<<n)-1; T=[U^(1<<i) for i in range(n)]
    assert rank(T)==n and len(set(T+[1<<i for i in range(n)]))==2*n
    c,s=F(4,5),F(3,5)
    a=sum(c**(2*n-(x.bit_count()+app(T,x).bit_count()))*
          s**(x.bit_count()+app(T,x).bit_count()) for x in range(1<<n))
    assert a==(1+(c*c-s*s)**n+(2*c*s)**n)/2 and a>F(1,2)

print("PASS",ncuts,"exact cut purities and rank witnesses,",ntrellis,
      "whole affine transducers, aggregate peak state count",mxstats)
