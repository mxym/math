#!/usr/bin/env python3
"""Exhaustive finite rank replay of the symplectic axis-exposure bound."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import prod
from random import Random
if not __debug__:
    raise RuntimeError("Run without -O")
R=Random(29644)

def span(A,p):
    a=[list(x) for x in A]
    if not a:return ()
    k=0
    for j in range(len(a[0])):
        i=next((i for i in range(k,len(a)) if a[i][j]),None)
        if i is None:continue
        d=pow(a[i][j],-1,p)
        a[k],a[i]=a[i],a[k]
        a[k]=[(d*x)%p for x in a[k]]
        for i in range(len(a)):
            if i==k:continue
            d=a[i][j]
            if d:
                a[i]=[(x-d*y)%p for x,y in zip(a[i],a[k])]
        k+=1
        if k==len(a):break
    return tuple(tuple(row) for row in a[:k])

def sym(x,y,p):
    return sum(a*d-b*c for a,b,c,d in zip(x[::2],x[1::2],y[::2],y[1::2]))%p
def lines(p):
    return tuple([(1,k) for k in range(p)]+[(0,1)])
def at(u,x,i,p):
    a,b=u
    return (a*x[2*i+1]-b*x[2*i])%p

@lru_cache(None)
def stats(G,n,p):
    l=len(G)
    if not l:return 0,0,0
    S=tuple(tuple(sym(x,y,p) for y in G) for x in G)
    r=len(span(S,p))//2
    m=0
    for basis in product((0,1),repeat=n):
        columns=tuple(tuple(x[2*j+k] for x in G) for j,k in enumerate(basis))
        m=max(m,len(span(columns,p)))
    return l,r,m

def without(G,i,p):
    return span([x[:2*i]+x[2*i+2:] for x in G],p)
def radicals(G,p):
    S=span([[sym(x,y,p) for y in G] for x in G],p)
    piv=[next(j for j,e in enumerate(x) if e) for x in S]
    rad=[]
    for j in range(len(G)):
        if j in piv:continue
        f=[0]*len(G);f[j]=1
        for row,k in zip(S,piv):f[k]=(-row[j])%p
        rad.append(tuple(sum(a*b for a,b in zip(f,col))%p for col in zip(*G)))
    assert all(all(sym(x,y,p)==0 for y in G) for x in rad)
    return tuple(rad)

@lru_cache(None)
def step(G,i,u,n,p):
    l,r,m=stats(G,n,p)
    vals=[at(u,row,i,p) for row in G]
    j=next((j for j,x in enumerate(vals) if x),None)
    if j is None:C=G
    else:
        a=pow(vals[j],-1,p)
        C=tuple(tuple((x-vals[k]*a*y)%p for x,y in zip(row,G[j]))
                for k,row in enumerate(G) if k!=j)
    B=without(C,i,p)
    ll,rr,mm=stats(B,n-1,p)
    lost_kernel=len(C)-ll
    loss=(l-r)-(ll-rr)-lost_kernel
    assert 0<=lost_kernel<=1
    assert loss==any(at(u,x,i,p) for x in radicals(G,p))
    assert mm>=rr and mm-rr >= m-r-2
    return B,loss

def direct(G,n,weights,p):
    D=F(0);nt=0
    for us in product(lines(p),repeat=n):
        prob=prod(w[lines(p).index(a)] for a,w in zip(us,weights))
        if not prob:continue
        M=[[at(u,x,i,p) for x in G] for i,u in enumerate(us)]
        d=len(G)-len(span(M,p))
        D+=prob*p**d
        nt+=1
    return D,nt

@lru_cache(None)
def active(G,weights,p,beta):
    n=len(weights)
    if not G or not n:return F(1)
    l,r,m=stats(G,n,p)
    if l==0:return F(1)
    rad=radicals(G,p)
    def bearing(rad):
        return next((i for i in range(len(rad[0])//2) if any(x[2*i] or x[2*i+1] for x in rad)),None) if rad else None
    # If nonsingular, peel an unused or a full site first.
    peel=False
    if rad:
        i=bearing(rad)
    else:
        i=next((i for i in range(n) if
                not any(x[2*i] or x[2*i+1] for x in G) or len(G)-len(without(G,i,p))==2),None)
        if i is not None:peel=True
        else:i=0
    branches=[]
    w=weights[:i]+weights[i+1:]
    for u,pr in zip(lines(p),weights[i]):
        if not pr:continue
        B,c=step(G,i,u,n,p)
        rr=radicals(B,p)
        if peel:
            ll,r1,m1=stats(B,n-1,p)
            assert m1-r1==m-r and c==0
        if not rad and not peel and rr:
            j=bearing(rr)
            ww=w[:j]+w[j+1:]
            for v,q in zip(lines(p),w[j]):
                if q:
                    C,z=step(B,j,v,n-1,p)
                    branches.append((pr*q,c+z,C,ww))
        else:
            branches.append((pr,c,B,w))
    assert sum(pr for pr,*_ in branches)==1
    if m>r and not peel:
        assert sum(pr for pr,c,*_ in branches if c)>=(1-beta)**2
    for pr,c,B,w in branches:
        _,r1,m1=stats(B,len(w),p)
        assert m1-r1>=m-r-4
    return sum(pr*F(1,p**c)*active(B,w,p,beta) for pr,c,B,w in branches)

def random_subspace(n,p):
    l=R.randrange(2*n+1)
    return span([[R.randrange(p) for _ in range(2*n)] for _ in range(l)],p)
def weights(n,p):
    out=[]
    while len(out)<n:
        w=[R.randrange(7) for _ in range(p+1)]
        if sum(u>0 for u in w)>1:
            out.append(tuple(F(u,sum(w)) for u in w))
    return tuple(out)

N=paths=ad=0
for p,t,reps in ((2,5,55),(3,4,44),(5,3,28)):
    largest=p+1
    for s in range(reps):
        n=R.randint(2,t)
        G=random_subspace(n,p)
        P=weights(n,p)
        if s%4==0:
            P=tuple((F(1,2),F(1,2))+(F(0),)*(largest-2) for _ in range(n))
        if s%4==1:
            P=tuple((F(9,10),F(1,10))+(F(0),)*(largest-2) for _ in range(n))
        beta=max(map(max,P))
        l,r,m=stats(G,n,p)
        brute,ct=direct(G,n,P,p)
        q=1-F(p-1,p)*(1-beta)**2
        assert m>=r and brute<=p**(l-r)*q**((m-r+3)//4)
        # Direct counting and adaptive projection/tower use separate logic.
        if s<20:
            assert brute==p**(l-r)*active(G,P,p,beta)
            ad+=1
        N+=1;paths+=ct
all3=0
W=((F(1,2),F(1,2),F(0)), (F(1,2),F(0),F(1,2)), (F(0),F(1,2),F(1,2)))
for k in range(7):
    for piv in combinations(range(6),k):
        cells=[(i,j) for i in range(k) for j in range(piv[i]+1,6) if j not in piv]
        for a in product((0,1),repeat=len(cells)):
            B=[[int(j==d) for j in range(6)] for d in piv]
            for (i,j),x in zip(cells,a):B[i][j]=x
            G=tuple(tuple(row) for row in B)
            l,r,m=stats(G,3,2)
            v,ct=direct(G,3,W,2)
            assert v<=2**(l-r)*F(7,8)**((m-r+3)//4)
            all3+=1
assert all3==2825

G=span([(0,1,0,0),(1,0,1,0)],2)
assert stats(G,2,2)==(2,1,2)
assert direct(G,2,((F(1,2),F(1,2),F(0)),)*2,2)[0]==F(3,2)
print("PASS",N,"finite subspaces over F2/F3/F5;",paths,
      "sampled-space axis tuples;",ad,"adaptive moment comparisons;",
      all3,"complete 3-qubit subspaces; CNOT geometry")
