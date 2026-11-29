"""Raw determinant products versus the independent cycle-space expression."""
from collections import defaultdict
from itertools import combinations, product
from math import comb
from random import Random

def kernel(rows,p,m):
    a = [[x%p for x in row] for row in rows]
    piv = []
    for j in range(m):
        u = next((i for i in range(len(piv),len(a)) if a[i][j]),None)
        if u is None: continue
        i=len(piv)
        a[i],a[u]=a[u],a[i]
        scale=pow(a[i][j],-1,p)
        a[i]=[x*scale%p for x in a[i]]
        for k,rr in enumerate(a):
            if k==i: continue
            z=rr[j]
            if z: a[k]=[(x-z*y)%p for x,y in zip(rr,a[i])]
        piv.append(j)
    columns=[]
    for s in range(m):
        if s in piv: continue
        r=[0]*m
        r[s]=1
        for j,row in zip(piv,a): r[j]=-row[s]%p
        columns.append(r)
    return columns

def power_product(cols, s, p, Q):
    m=len(s)
    a={(0,)*m:1}
    for col in cols:
        for _ in range(Q):
            b=defaultdict(int)
            for w,c in a.items():
                for j,d in enumerate(col):
                    if d and w[j]<s[j]:
                        v=w[:j]+(w[j]+1,)+w[j+1:]
                        b[v]=(b[v]+c*d)%p
            a={v:c for v,c in b.items() if c}
    return a.get(s,0)

def expand(edge,a,q,p,n):
    b={}
    totals=[0]*n
    pure=[0]*n
    for (u,v),t in zip(edge,a):
        totals[u]+=t
        totals[v]+=t
        pure[u]+=t
    if max(totals,default=0)>2*(q-1): return {},0
    weights=[[(-1)**r*comb(t,r)%p for r in range(t+1)] for t in a]
    paths=0
    for rs in product(*(range(t+1) for t in a)):
        paths+=1
        x=pure.copy()
        c=1
        for (u,v),r,wb in zip(edge,rs,weights):
            x[u]-=r; x[v]+=r
            c=c*wb[r]%p
        if all(0<=y<q and 0<=d-y<q for y,d in zip(x,totals)):
            X=tuple(x)
            b[X]=(b.get(X,0)+c)%p
    return b,paths

rng=Random(1871)
profiles=terms=targets=below=tight=top=0
panels=[]
V=tuple(combinations(range(4),2))
for M in range(64):
    ed=tuple(e for i,e in enumerate(V) if M>>i&1)
    panels += [(4,ed,2,1),(4,ed,3,1)]
for _ in range(40):
    n=rng.randint(4,6)
    es=tuple(combinations(range(n),2))
    ed=tuple(sorted(rng.sample(es,rng.randint(2,min(7,len(es))))))
    p,e=rng.choice([(2,2),(2,3),(3,2),(5,1)])
    panels.append((n,ed,p,e))
for n,ed,p,e in panels:
    m=len(ed)
    q=p**e; Q=q-1
    B=[[((i==v)-(i==u)) for u,v in ed] for i in range(n)]
    C=kernel(B,p,m)
    g=len(C)
    if q**m<=100:
        arr=list(product(range(q),repeat=m))
    else:
        arr=[tuple(rng.randrange(q) for _ in range(m)) for _ in range(8)]
    arr.append((Q,)*m)
    for _ in range(6):
        s=[0]*m
        for __ in range(g*Q):
            j=rng.choice([i for i in range(m) if s[i]<Q])
            s[j]+=1
        arr.append(tuple(Q-a for a in s))
    for a in set(arr):
        X,count=expand(ed,a,q,p,n)
        terms+=count
        profiles+=1
        if not X: continue
        targets+=len(X)
        s=tuple(Q-x for x in a)
        if sum(s)<g*Q:
            assert not any(X.values()),(ed,p,q,a,X)
            below+=1
        if sum(s)==g*Q:
            c=power_product(C,s,p,Q)
            assert all(v==c for v in X.values()),(ed,p,q,a,c,X)
            tight+=1
        if any(X.values()):
            assert sum(x//(q//p) for x in s)>=g*(p-1)
            top+=1
print(f"graph cycle transfer: {len(panels)} panels; {profiles} power profiles; {terms} raw splits; {targets} feasible target coefficients")
print(f"verified {below} below-critical cancellations; {tight} tight equal-coefficient profiles; {top} first-digit checks")
ed=tuple(combinations(range(4),2))
X,_=expand(ed,(1,)*6,3,3,4)
assert X and not any(X.values())
print(f"K4 in characteristic three: all {len(X)} compatible targets cancel")
