#!/usr/bin/env python3
"""Finite exact rank-one fibres, adaptive harvesting and observer augmentation."""
from fractions import Fraction as Q
from itertools import product, combinations
from random import Random
from collections import Counter

if not __debug__:
    raise RuntimeError("Do not run with -O")

def pa(x): return x.bit_count()&1
def dot(x,y): return pa(x&y)
def rk(M):
    P={}
    for x in M:
        while x:
            b=x.bit_length()
            if b in P:x^=P[b]
            else:P[b]=x;break
    return len(P)
def mv(M,x):return sum(dot(v,x)<<i for i,v in enumerate(M))
def ker(M,n):return [x for x in range(1<<n) if mv(M,x)==0]
def subbasis(V,t=None):
    S={0};B=[]
    for x in V:
        if x not in S:
            B.append(x);S|={x^s for s in S}
            if t is not None and len(B)==t:break
    return B
def add_outer(A,u):return [a^(u if u>>j&1 else 0) for j,a in enumerate(A)]
def add_set(A,U,x):
    for j,u in enumerate(U):
        if x>>j&1:A=add_outer(A,u)
    return A
def sym(n,bits):
    E=list(combinations(range(n),2))+[(j,j) for j in range(n)]
    A=[0]*n
    for j,(u,v) in enumerate(E):
        if bits>>j&1:
            A[u]^=1<<v
            if u!=v:A[v]^=1<<u
    return A
def rndsym(n,rng):
    return sym(n,rng.randrange(1<<(n*(n+1)//2)))
def subsets(T):
    for a in range(1<<len(T)):
        yield sum(1<<v for j,v in enumerate(T) if a>>j&1)

rng=Random(374251)
stats=[0,0,0,0]
min_fair,min_biased=Q(1),Q(1)
for case in range(400):
    n,m=rng.randrange(1,7),rng.randrange(1,9)
    A=rndsym(n,rng);U=[rng.randrange(1<<n) for _ in range(m)]
    K=[n-rk(add_set(A,U,a)) for a in range(1<<m)]
    if not max(K):continue
    stats[0]+=1
    assert (p:=Q(sum(v>0 for v in K),1<<m))>=Q(1,4)
    min_fair=min(min_fair,p)
    assert (p0:=Q(sum(4**(m-x.bit_count()) for x,v in enumerate(K) if v),5**m))>=Q(1,25)
    min_biased=min(min_biased,p0)
    # A direct adaptive exposure terminal replay; success can discard failures.
    d=min(max(K),2+case%2)
    if d<2 or case>=200:continue
    seen=set()
    def walk(cur,R,depth=0):
        if not R:
            assert cur not in seen;seen.add(cur)
            return Q(1),depth
        M=add_set(A,U,cur);V=subbasis(ker(M,n),d)
        assert len(V)==d
        E=[(j,mv(V,U[j])) for j in R]
        ell=max(range(1,1<<d),key=lambda s:sum(c in (0,s) for _,c in E))
        T=[j for j,c in E if c in (0,ell)]
        assert len(T)*(2**d-1)>=len(R)
        keep=[];mask=sum(1<<j for j in T)
        for b in subsets(T):
            c=(cur&~mask)|b
            if K[c]>=d:keep.append(c)
        assert Q(len(keep),1<<len(T))>=Q(1,4)
        V=[walk(c,[q for q in R if q not in T],depth+1) for c in keep]
        stats[1]+=1
        return Q(sum(v for v,z in V),1<<len(T)),max(z for v,z in V)
    p,h=walk(next(x for x,v in enumerate(K) if v>=d),list(range(m)))
    assert p==Q(len(seen),1<<m)>=Q(1,4)**h
    assert p<=Q(sum(v>=d for v in K),1<<m)
    stats[2]+=1
print("PASS rank-one families / nonempty exposure nodes / complete schedules:",
      *stats[:3],"small sampled minima:",min_fair,min_biased)

# Explicit biased family attaining the one-step δ² bound.
A=[2,1];U=[1,2]
assert [rk(add_set(A,U,j)) for j in range(4)]==[2,2,2,1]

obs=[0,0,0,0,0]
for case in range(82):
    k=1+case%3;r=1+rng.randrange(4);m=r+k+case%2
    # W zero on the chosen logical pivot rows and identity on some physical
    # nonpivot rows, so [M,W] has rank r+k. Extra x-shift types optional.
    U=[1<<j for j in range(r)]+[rng.randrange(1<<r) for _ in range(m-r)]
    W=[0]*r+[1<<j for j in range(k)]+[rng.randrange(1<<k) for _ in range(m-r-k)]
    A=rndsym(r,rng);C=[rng.randrange(1<<r) for _ in range(k)]
    def AC(x):
        R=add_set(A,U,x);D=list(C)
        for i,(u,w) in enumerate(zip(U,W)):
            if x>>i&1:D=[v^(u if w>>j&1 else 0) for j,v in enumerate(D)]
        return R,D
    true=[len(ker(a+c,r))>1 for a,c in (AC(x) for x in range(1<<m))]
    if not any(true):continue
    obs[0]+=1
    nonzero_find=[x for x,v in enumerate(true) if v]
    x=max(nonzero_find,key=lambda x:(len(ker(AC(x)[0],r))<=1<<k,rk(AC(x)[0])<r-1))
    a,c=AC(x);K=ker(a,r);d=len(K).bit_length()-1
    assert 1<=d
    if d>=k+1:
        for x0,v in enumerate(true):
            assert len(ker(AC(x0)[0],r))<1<<(k+1) or v
        obs[1]+=1
        continue
    j=k-d+1
    seen=[mv(c,v) for v in K]
    T=subbasis(ker(seen,k),j)
    assert len(T)==j
    obs[2]+=rk([mv(c,v) for v in K])>0
    def re(p):
        return sum(pa(p&c0)<<x for x,c0 in enumerate(T))
    lower=tuple(1<<i for i in range(j))+tuple((1<<i)|(1<<l) for i,l in combinations(range(j),2))
    def append(A,C,D):
        C1=[sum((mv(C,1<<i)&u).bit_count()%2<<i for i in range(r)) for u in T]
        return [row|(mv(C1,1<<i)<<r) for i,row in enumerate(A)]+[
                row|(D[i]<<r) for i,row in enumerate(C1)]
    assert any(r+j-rk(append(a,c,add_set([0]*j,lower,y)))>=k+1 for y in range(1<<len(lower)))
    # Realize the physical updates in the full symmetric augmented matrix,
    # including bottom-bottom outer-product terms.
    L=append(A,C,[0]*j);WW=[u|(re(w)<<r) for u,w in zip(U,W)]
    for x0,v in enumerate(true):
        A0=add_set(L,WW,x0)
        for y in range(1<<len(lower)):
            n0=r+j-rk(add_set(A0,[e<<r for e in lower],y))
            assert n0<k+1 or v
            obs[3]+=1;obs[4]+=n0>=k+1
assert obs[0]>10 and obs[2]>0 and obs[4]>0
print("PASS nonuniform codes / large base cases / active observer cases / augmented completions / forced witnesses:",*obs)

for n in range(2,11):
    cnt=0
    for a in range(1<<n):
        A=[(1<<i)^(((a>>i)&1)<<((i+1)%n)) for i in range(n)]
        cnt+=rk(A)<n
    assert cnt==1
print("PASS directed-cycle nonsymmetric exception through n=10")
