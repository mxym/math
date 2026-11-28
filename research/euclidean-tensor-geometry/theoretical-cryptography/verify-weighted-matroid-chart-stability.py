#!/usr/bin/env python3
"""Exact replays for weighted-matroid-chart-stability.md, stdlib only."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import log, sqrt
from random import Random

def rank(rows,p):
    A=[list(x) for x in rows]
    if not A:return 0
    j=0
    for c in range(len(A[0])):
        k=next((k for k in range(j,len(A)) if A[k][c]%p),None)
        if k is None: continue
        A[j],A[k]=A[k],A[j]
        a=pow(A[j][c]%p,-1,p)
        A[j]=[(a*x)%p for x in A[j]]
        for k in range(j+1,len(A)):
            b=A[k][c]%p
            A[k]=[(u-b*v)%p for u,v in zip(A[k],A[j])]
        j+=1
        if j==len(A): break
    return j

def basis_family(p,A):
    B=[C for C in combinations(range(len(A)),len(A[0])) if rank([A[i] for i in C],p)==len(C)]
    assert len(B)>0 and all(any(i not in C for C in B) for i in range(len(A)))
    return B

def round_checks():
    rng=Random(9823)
    p2=[(1,0),(0,1),(1,1)]
    fan=[a for a in product(range(2),repeat=3) if any(a)]
    p3=[(1,a) for a in range(3)]+[(0,1)]
    dis=[a+(0,0) for a in p3[:3]]+[(0,0)+a for a in p3]
    cnt=0
    rat=[]
    for p,A,t0 in ((2,p2,Q(2,3)),(2,fan,Q(3,7)),(3,p3,Q(1,2)),(3,dis,Q(2,3))):
        B=basis_family(p,A);r=len(A[0]);m=len(A)
        universe=(1<<m)-1
        R=[rank([A[i] for i in range(m) if s>>i&1],p) for s in range(1<<m)]
        t=max(Q(r-R[universe^s],s.bit_count()) for s in range(1,1<<m))
        assert t==t0
        RT=[]
        for U in range(1<<m):
            RT.append(min(R[S]+t*(U^S).bit_count() for S in range(1<<m) if S&~U==0))
        assert RT[universe]==r
        for pi in (tuple(range(m)),tuple(reversed(range(m)))):
            j=0;x={}
            for i in pi:
                x[i]=RT[j|1<<i]-RT[j]
                j|=1<<i
            assert sum(x.values())==r and all(0<=v<=t for v in x.values())
            assert all(sum(v for i,v in x.items() if S>>i&1)<=R[S] for S in range(1<<m))
        X=list(product(range(p),repeat=r))
        rowvals=[[sum(x*y for x,y in zip(u,a))%p for u in X] for a in A]
        E=lambda f:sum(f)/len(f)
        mean0=lambda f:[z-E(f) for z in f]
        norm2=lambda f:E([z*z for z in f])
        dot=lambda f,g:E([z*y for z,y in zip(f,g)])
        def project(f,Y):
            P=defaultdict(Q)
            for v,y in zip(f,Y):P[y]+=v*p/len(f)
            return [P[y] for y in Y]
        for _ in range(15):
            w=[rng.randrange(1,10) for C in B]
            cs=[sum(wj for C,wj in zip(B,w) if i not in C) for i in range(m)]
            k=min(cs)
            f=mean0([Q(rng.randrange(-7,8)) for v in X])
            psi=mean0([Q((z>0)-(z<0)) for z in f])
            ps=[project(psi,Y) for Y in rowvals]
            fs=[project(f,Y) for Y in rowvals]
            rest=[v-sum(m0) for v,m0 in zip(psi,zip(*ps))]
            normcost=Q(0);iden=Q(0)
            for C,wj in zip(B,w):
                g=[a/sum(w)+sum(ps[i][j]/cs[i] for i in range(m) if i not in C)
                   for j,a in enumerate(rest)]
                lin=[z-sum(fs[i][j] for i in C) for j,z in enumerate(f)]
                normcost+=wj*norm2(g);iden+=wj*dot(g,lin)
            assert normcost<=Q(1,k)
            assert iden==dot(psi,f)
            cnt+=1
        rat.append(str(t))
    return cnt,rat

def scalars():
    # F4 = F2[a]/(a^2+a+1), rank-two readouts x,y,x+y,x+a*y.
    def mul(a,b):
        v=0
        for i in range(2):
            if a>>i&1:v^=b<<i
        if v&4:v^=7
        return v
    subs=[{0},{0,1},{0,2},{0,3},{0,1,2,3}]
    passing=[]
    for A,B in product(subs,repeat=2):
        if A==B=={mul(2,b) for b in B}:passing.append(len(A))
    assert passing==[1,4]
    return len(subs)**2

def sharp():
    eta=Q(0);K=5
    r=[]
    for b in (.02,.01,.003,.001):
        eta=K*sum(x*log(2*x) for x in (.5+b,.5-b))
        r.append(b/sqrt(eta/(2*K)))
    assert all(a<c for a,c in zip(r,r[1:])) and r[-1]>.99999
    return r[-1]

if __name__=='__main__':
    print("PASS weighted chart identities and basis-cap ratios:",round_checks())
    print("PASS finite-scalar constraints:",scalars())
    print("PASS sharp perturbation ratio:",sharp())
