#!/usr/bin/env python3
"""Exhaustive bipartition controls for small one-hot coefficient tables."""
from collections import Counter, defaultdict
from itertools import combinations, product
from random import Random

def ormul(P,Q,p):
    ans=defaultdict(int)
    for a,x in P.items():
        for b,y in Q.items():
            ans[a^b,a&b]+=x*y
    return {k:v%p for k,v in ans.items() if v%p}
def derivative(P,k):
    return {x^k:c for x,c in P.items() if x&k}
def groups(X,edges):
    company={x:{x} for x in X}
    for a,b in edges:
        if company[a] is company[b]:continue
        s=company[a]|company[b]
        for x in s: company[x]=s
    return sorted(set(tuple(sorted(s)) for s in company.values()))
def multi_groups(T,p):
    m=len(next(iter(T)))
    var=sorted({(i,a) for x in T for i,a in enumerate(x)})
    U={k:1<<j for j,k in enumerate(var)}
    H={sum(U[i,a] for i,a in enumerate(x)):c for x,c in T.items()}
    assert len(H)==len(T)
    D={u:derivative(H,U[u]) for u in var}
    links=[]
    for u,v in combinations(var,2):
        if ormul(H,derivative(D[u],U[v]),p)!=ormul(D[u],D[v],p):
            links.append((u,v))
    ff=groups(var,links)
    out=sorted({tuple(sorted({i for i,j in F})) for F in ff})
    assert sum(map(len,out))==m
    return out
def add_groups(T):
    m=len(next(iter(T)))
    links=[]
    for u in T:
        S=[i for i,a in enumerate(u) if a]
        if S: links.extend((S[0],j) for j in S[1:])
    return groups(range(m),links)
def proj(u,inds):return tuple(u[i] for i in inds)
def rankcut(T,S,p):
    m=len(next(iter(T))); V=tuple(i for i in range(m) if i not in S)
    W={(proj(u,S),proj(u,V)):c for u,c in T.items()}
    rs={x for x,y in W}; cs={y for x,y in W}
    (x0,y0),t=next(iter(W.items()))
    return all((t*W.get((x,y),0)-W.get((x,y0),0)*W.get((x0,y),0))%p==0
               for x in rs for y in cs)
def unioncut(S,G):return all(not(set(g)&S) or set(g)<=S for g in G)
def mul(X,Y,mod):
    return {a+b:c*d%mod for a,c in X.items() for b,d in Y.items() if c*d%mod}
def table_copy(L,ms):
    E={}
    for i,P in enumerate(L):
        for u,c in P.items():
            assert len(u)==1
            key=(0,)*i+u+(0,)*(len(L)-i-1)
            E[key]=(E.get(key,0)+c)%ms
    return {u:c for u,c in E.items() if c}
def active(T):
    return all(any(u[i] for u in T) for i in range(len(next(iter(T)))))
def norm(T,p):
    c=pow(T[min(T)],-1,p)
    return {u:c*v%p for u,v in T.items()}

rng=Random(20261129)
samples=bip=mult_ok=add_ok=slices=0
for p,m in product((2,3,5),range(2,5)):
    coords=list(product(range(3),repeat=m))
    cases=[]
    small=({(1,):1,(2,):p-1},{(0,):1,(1,):1,(2,):p-1},
           {(0,):1,(2,):1})
    for idx in range(16):
        case={u:rng.randrange(1,p) for u in coords if rng.randrange(16)<5}
        if case and active(case):cases.append(case)
        axis=[small[rng.randrange(3)] for _ in range(m)]
        A=table_copy(axis,p)
        if active(A):cases.append(A)
        P={():1}
        for v in axis: P=mul(P,v,p)
        assert active(P);cases.append(P)
        A=table_copy(axis[:m-1],p);P=mul(A,axis[-1],p)
        if active(P):cases.append(P)
    for T in cases:
        M=multi_groups(T,p); A=add_groups(T);samples+=1
        assert len(M)==1 or len(A)==1
        for mask in range(1,(1<<m)-1):
            S={i for i in range(m) if mask>>i&1}
            mult_result=rankcut(T,tuple(sorted(S)),p)
            plus_result=not any(any(u[i] for i in S) and
                any(u[i] for i in range(m) if i not in S) for u in T)
            assert unioncut(S,M)==mult_result
            assert unioncut(S,A)==plus_result
            bip+=1;mult_ok+=mult_result;add_ok+=plus_result
        pivot=next(iter(T))
        if len(M)>1:
            factors=[]
            for S0 in M:
                R=tuple(i for i in range(m) if i not in S0)
                P={proj(u,S0):c for u,c in T.items() if proj(u,R)==proj(pivot,R)}
                assert proj(pivot,S0) in P
                factors.append(P);slices+=1
            got={}
            for cells in product(*(P.items() for P in factors)):
                u=[0]*m; val=1
                for ids,(v,c) in zip(M,cells):
                    for i,x in zip(ids,v):u[i]=x
                    val=val*c%p
                got[tuple(u)]=val
            assert norm(got,p)==norm(T,p)
print("coefficient tables / full bipartitions / product splits / sum splits:",samples,bip,mult_ok,add_ok)
print("nonzero pivot slice factors / signed finite field replays:",slices,3)
