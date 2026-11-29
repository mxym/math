#!/usr/bin/env python3
"""Exact finite checks for FactorDephasedRotationTruncation.md."""
from fractions import Fraction as F
from itertools import product
from random import Random

if not __debug__:
    raise RuntimeError("Use normal Python, without -O.")


def mul(a,b):
    return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]


def add(a,b):
    return a[0]+b[0],a[1]+b[1]


def scale(w,a):
    return w*a[0],w*a[1]


def norm2(a):
    return a[0]*a[0]+a[1]*a[1]


ONE=(F(1),F(0))
ZERO=(F(0),F(0))


def dense(H,edges):
    T=ZERO
    M=len(H)
    for s in product((1,-1),repeat=M):
        val=ONE
        for a,b in zip(s,H):
            val=mul(val,b[a==-1])
        coeff=F(1)
        for i,j,p,q in edges:
            coeff*=p if s[i]==s[j] else q
        T=add(T,scale(coeff,val))
    return scale(F(1,2**M),T)


def normalize(H,edges):
    H=[list(x) for x in H]
    norm=F(1)
    E=[]
    for u,v,p,q in edges:
        M=max(abs(p),abs(q))
        if not M:
            return H,E,F(0)
        norm*=M
        s=1 if p>=0 else -1
        t=1 if q>=0 else -1
        norm*=s
        if s!=t:
            for a in (u,v):
                H[a][1]=scale(-1,H[a][1])
        tau=1 if abs(p)>=abs(q) else -1
        pr=1-min(abs(p),abs(q))/M
        E.append((u,v,tau,pr))
    return H,E,norm


def full(H,E,R):
    n=len(H)
    def leaf(G,C,r):
        products={}
        for a,b,hh in zip(G,C,H):
            x,y=products.get(a,(ONE,ONE))
            products[a]=mul(x,hh[b==-1]),mul(y,hh[b==1])
        ret=ONE
        for x,y in products.values():
            ret=mul(ret,scale(F(1,2),add(x,y)))
        return scale(F(1,2**r),ret)
    states=0
    def rec(j,C,T,r):
        nonlocal states
        states+=1
        if j==len(E):
            return leaf(C,T,r)
        u,v,s,p=E[j]
        if C[u]==C[v]:
            rest=rec(j+1,C,T,r)
            return rest if T[u]*T[v]==s else scale(1-p,rest)
        acc=scale(1-p,rec(j+1,C,T,r))
        if p and r<R:
            T2=T.copy()
            C2=C.copy()
            change=T[u]*T[v]*s
            for a,z in enumerate(C):
                if z==C[v]:
                    C2[a]=C[u]
                    T2[a]*=change
            acc=add(acc,scale(p,rec(j+1,C2,T2,r+1)))
        return acc
    result=rec(0,list(range(n)),[1]*n,0)
    return result,states


def spectral_rank(n,E):
    root=list(range(n))
    r=0
    for a,b,x,y in E:
        if abs(x)==abs(y)==1:
            continue
        s,t=root[a],root[b]
        if s!=t:
            root=[s if u==t else u for u in root]
            r+=1
    active=[(abs(x)+abs(y))/2 for u,v,x,y in E if not abs(x)==abs(y)==1]
    return (max(active) if active else F(1)),r


def general():
    rng=Random(176)
    values=(F(-1),F(-3,4),F(-1,10),F(0),F(1,7),F(1,2),F(3,4),F(1))
    complexu=(ONE,ZERO,(F(1,2),F(1,2)),(F(-3,5),F(4,5)),
              (F(0),F(1,2)),(F(3,5),F(-4,5)))
    comparisons=ce=0
    for k in range(64):
        n=rng.randint(2,7)
        H=[(rng.choice(complexu),rng.choice(complexu)) for i in range(n)]
        E=[]
        for _ in range(rng.randint(0,10)):
            a,b=sorted(rng.sample(range(n),2))
            E.append((a,b,rng.choice(values),rng.choice(values)))
        true=dense(H,E)
        hh,ee,N=normalize(H,E)
        for R in range(n):
            truncated,states=full(hh,ee,R)
            ans=scale(N,truncated)
            err=add(ans,scale(-1,true))
            assert norm2(err)<=F(1,2**(2*(R+1)))
            if R==n-1:
                assert ans==true
            comparisons+=1
        gamma,r=spectral_rank(n,E)
        assert norm2(true)<=gamma**(2*r)
        ce+=1
    return comparisons,ce


def sharp():
    for n in range(1,9):
        H=[(ONE,ONE) for _ in range(n)]
        for shift in (False,True):
            E=[(j-1,j,F(1,2) if shift else F(1),F(1) if shift else F(1,2))
               for j in range(1,n)]
            assert dense(H,E)==(F(3,4)**(n-1),F(0))
    return 16


if __name__ == "__main__":
    print("EXACT rank-cutoff/reconstruction and forest cases",*general())
    print("EXACT sharp signed-tree cases",sharp())
    print("PASS")
