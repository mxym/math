#!/usr/bin/env python3
"""Exhaustive small support charts, finite-field gain checks, and supplied forward sums."""
from functools import lru_cache
from itertools import permutations, product
from math import gcd, prod
from random import Random


def rot(x,i,n):
    return ((x<<i)|(x>>(n-i))) & ((1<<n)-1)


@lru_cache(None)
def rooted(n):
    if n==1:
        return ((),)
    base=[(m,t) for m in range(1,n) for t in rooted(m)]
    acc=[]
    def go(left,lo,tmp):
        if not left:
            acc.append(tuple(sorted(tmp)))
            return
        for i in range(lo,len(base)):
            m,t=base[i]
            if m>left:
                break
            go(left-m,i,tmp+[t])
    go(n-1,0,[])
    return tuple(sorted(set(acc)))


def trees(n):
    def key(G,u,p):
        return tuple(sorted(key(G,w,u) for w in G[u] if w!=p))
    seen=set()
    for t in rooted(n):
        G=[]
        def add(x,p):
            v=len(G)
            G.append([])
            if p>=0:
                G[p].append(v)
                G[v].append(p)
            for w in x:
                add(w,v)
        add(t,-1)
        k=min(key(G,v,-1) for v in range(n))
        if k not in seen:
            seen.add(k)
            yield G


def oriented_paths(G):
    n=len(G)-1
    idx={(u,v):i for i,(u,v) in enumerate((u,v) for u in range(n+1) for v in G[u] if u<v)}
    ans={}
    for u in range(n+1):
        def visit(v,p,mask,row):
            if u<v:
                ans.setdefault(mask.bit_count(),{})[mask]=tuple(row)
            for w in G[v]:
                if w!=p:
                    i=idx[min(v,w),max(v,w)]
                    row[i]=1 if v<w else -1
                    visit(w,v,mask|(1<<i),row)
                    row[i]=0
        visit(u,-1,0,[0]*n)
    return ans


@lru_cache(None)
def charts(n):
    C={0:tuple((0,)*n for i in range(n))}
    waiting={a:tuple(sorted({rot(a,i,n) for i in range(n)}))
             for a in range(1,1<<n) if a==min(rot(a,i,n) for i in range(n))}
    count=0
    for G in trees(n+1):
        paths=oriented_paths(G)
        for a,ors in tuple(waiting.items()):
            P=paths.get(a.bit_count(),{})
            if len(P)<len(ors):
                continue
            inside=[i for i in range(n) if a>>i&1]
            outside=[i for i in range(n) if not(a>>i&1)]
            sets=[tuple(i for i in range(n) if u>>i&1) for u in ors[1:]]
            matched=False
            for x in P:
                ins=[1<<i for i in range(n) if x>>i&1]
                outs=[1<<i for i in range(n) if not(x>>i&1)]
                for ii in permutations(ins):
                    for oo in permutations(outs):
                        v=dict(zip(inside+outside,ii+oo))
                        count+=1
                        if all(sum(v[i] for i in part) in P for part in sets):
                            C[a]=tuple(tuple(P[sum(v[k] for k in range(n)
                                                   if rot(a,j,n)>>k&1)][v[i].bit_length()-1]
                                            for j in range(n))
                                       for i in range(n))
                            del waiting[a]
                            matched=True
                            break
                    if matched:
                        break
                if matched:
                    break
    return C,count


def matrix(a,p,wrap):
    n=len(a)
    return tuple(tuple(a[(i-j)%n]*(wrap if i<j else 1)%p for j in range(n)) for i in range(n))


def support(a):
    return sum(1<<j for j,v in enumerate(a) if v)


def formula(a,p):
    n=len(a)
    S=support(a)
    if S==0:
        return True
    m=min(m for m in range(1,n+1) if rot(S,m,n)==S)
    B=a[:m]
    loc=[j for j,v in enumerate(B) if v]
    if len(loc)>2:
        return False
    h=n//m
    u=loc[0]
    c=(-1 if h==1 else a[u]*pow(a[u+m],-1,p))%p
    if pow(c,h,p)!=(-1)%p or any(a[r+m*j]!=B[r]*pow(pow(c,-1,p),j,p)%p
                                    for r in range(m) for j in range(h)):
        return False
    if len(loc)==1:
        return True
    delta=loc[1]-u
    g=gcd(delta,m)
    lam=B[loc[1]]*pow(B[u],-1,p)%p
    return pow(-lam,m//g,p)*pow(c,delta//g,p)%p==1


def gain_equivalent(a,p,chart):
    n=len(a)
    A=matrix(a,p,-1)
    edges=[[] for _ in range(2*n)]
    for i in range(n):
        for j in range(n):
            if A[i][j]:
                assert chart[i][j] in (-1,1)
                z=A[i][j]*chart[i][j]%p
                edges[i].append((n+j,z))
                edges[n+j].append((i,z))
            else:
                assert chart[i][j]==0
    potentials=[0]*(2*n)
    for v in range(2*n):
        if potentials[v]:
            continue
        potentials[v]=1
        stack=[v]
        while stack:
            u=stack.pop()
            for w,z in edges[u]:
                required=z*pow(potentials[u],-1,p)%p
                if not potentials[w]:
                    potentials[w]=required
                    stack.append(w)
                elif potentials[w]!=required:
                    return False
    return True


def count_formula(n,p):
    if p==2:
        return (2*n*n+4)//3
    v=((p-1)&-(p-1)).bit_length()-1
    d=min(n.bit_length()-1,v-1)
    return 1+n*(p-1)*(d+1+sum((d-k+1)*2**(2*k-2) for k in range(2,d+1)))


support_cases=0
perm_cases=0
for n in range(1,9):
    C,total=charts(n)
    perm_cases+=total
    for S in range(1<<n):
        ca=min(rot(S,j,n) for j in range(n))
        m=min(m for m in range(1,n+1) if rot(S,m,n)==S)
        assert (ca in C) == ((S&((1<<m)-1)).bit_count()<=2)
        support_cases+=1
print('PASS independent tree charts and label permutations:',support_cases,perm_cases)

cases=0
for p,n in ((2,8),(3,8),(3,5),(3,6),(5,3),(5,4),(7,4),(17,4)):
    C=charts(n)[0]
    cache={}
    good=0
    for a in product(range(p),repeat=n):
        S=support(a)
        if S not in cache:
            ca=min(rot(S,j,n) for j in range(n))
            sh=next(j for j in range(n) if rot(ca,j,n)==S)
            cache[S]=None if ca not in C else tuple(tuple(C[ca][i][(j+sh)%n] for j in range(n)) for i in range(n))
        X=cache[S]
        actual=(X is not None and gain_equivalent(a,p,X))
        assert actual==formula(a,p),(p,n,a,actual)
        good+=actual
        cases+=1
    if n&(n-1)==0:
        assert good==count_formula(n,p),(p,n,good)
print('PASS gain compatibility, period/eigenvalue condition, exact dyadic counts:',cases)


def mm(A,B,q):
    return [[sum(A[i][k]*B[k][j] for k in range(q)) for j in range(q)] for i in range(q)]


def transfer(B,c,h,p,P,Q,z):
    m=len(B)
    C=matrix(B,p,c)
    G=[]
    W=[]
    for r in range(m):
        v=[1]+[0]*(p-1)
        for j in range(h):
            u=pow(c,j,p)
            a=Q[r+m*j]
            v=[sum(v[(w-u*k)%p]*a[k] for k in range(p)) for w in range(p)]
        G.append(v)
        W.append([prod(P[r+m*j][(z[r+m*j]-pow(pow(c,-1,p),j,p)*w)%p]
                       for j in range(h)) for w in range(p)])
    nz=[i for i,x in enumerate(B) if x]
    if len(nz)==1:
        return prod(sum(G[j][k]*W[(j+nz[0])%m][C[(j+nz[0])%m][j]*k%p]
                        for k in range(p)) for j in range(m))
    lo,hi=nz
    d=hi-lo
    marked=set()
    final=1
    for j in range(m):
        if j in marked:
            continue
        i=j
        acc=[[int(x==y) for y in range(p)] for x in range(p)]
        while i not in marked:
            marked.add(i)
            k=(i+d)%m
            r=(i+hi)%m
            T=[[G[i][x]*W[r][(C[r][i]*x+C[r][k]*y)%p] for y in range(p)] for x in range(p)]
            acc=mm(acc,T,p)
            i=k
        final*=sum(acc[x][x] for x in range(p))
    return final

random=Random(100501)
rows=0
for p,m,h,c,B in (
    (2,2,2,1,(1,0)),(2,4,1,1,(1,1,0,0)),(2,2,2,1,(1,1)),
    (3,4,1,2,(1,1,0,0)),(5,2,2,2,(0,3)),(5,4,1,4,(0,2,0,3)),
    (5,2,2,3,(2,1)), (3,3,1,2,(1,0,2)),(17,1,4,2,(4,))):
    n=m*h
    if pow(c,h,p)!=p-1:
        continue
    a=tuple(B[r]*pow(pow(c,-1,p),j,p)%p for j in range(h) for r in range(m))
    M=matrix(a,p,-1)
    for _ in range(15):
        P=[[random.randrange(0,6) for k in range(p)] for i in range(n)]
        Q=[[random.randrange(0,6) for k in range(p)] for i in range(n)]
        z=[random.randrange(p) for i in range(n)]
        brute=sum(prod(Q[i][y[i]]*P[i][(z[i]-sum(M[i][j]*y[j] for j in range(n)))%p]
                       for i in range(n)) for y in product(range(p),repeat=n))
        assert brute==transfer(B,c,h,p,P,Q,z)
        rows+=1
print('PASS supplied compressed transfer sums:',rows)
