#!/usr/bin/env python3
"""Independent exact checks using digit-factor recognition and direct pair frequencies."""
from collections import deque,Counter
from fractions import Fraction as F
from itertools import product
from functools import lru_cache

def mismatch_dfa(sigma,first):
    b=len(sigma[0]); d=len(sigma)
    digits=range(b); letters=range(d)
    A=tuple(product(digits,repeat=3))
    cols=tuple(tuple(row[j] for row in sigma) for j in digits)
    @lru_cache(None)
    def prepend(T,j):
        return tuple(T[k] for k in cols[j])
    def step(q,abc):
        a,c,n=abc
        e,h,borrow,U,V=q
        for t in digits:
            ee,u=divmod(a+t+e,b)
            hh,v=divmod(c+t+h,b)
            yield (ee,hh,int(t-n-borrow<0),prepend(U,u),prepend(V,v))
    def no_bad(S):
        return not any(w and U[cols[e][first]]!=V[cols[h][first]]
                       for e,h,w,U,V in S)
    ident=tuple(letters)
    root=frozenset([(0,0,0,ident,ident)])
    Q=[root]; mp={root:0}; out=[]; accept=[]
    for S in Q:
        row=[]; accept.append(int(no_bad(S)))
        for abc in A:
            T=frozenset(y for q in S for y in step(q,abc))
            if T not in mp: mp[T]=len(Q);Q.append(T)
            row.append(mp[T])
        out.append(row)
    # Moore minimization; every state is reachable from root.
    p=accept
    while True:
        names={}; nxt=[]
        for i,row in enumerate(out):
            sig=(p[i],*(p[j] for j in row))
            nxt.append(names.setdefault(sig,len(names)))
        if len(names)==len(set(p)): p=nxt;break
        p=nxt
    rep={i:j for j,i in enumerate(p)}
    return A,tuple(tuple(p[j] for j in out[rep[i]]) for i in range(len(rep))),tuple(accept[rep[i]] for i in range(len(rep))),len(Q)

def project(M,a):
    """(I-M)v=0, v+(I-M)y=a, chosen free variables zero."""
    n=len(M)
    D=[[F(i==j)-M[i][j] for j in range(n)] for i in range(n)]
    Q=[v+[F(0)]*n+[F(0)] for v in D]
    Q += [[F(i==j) for j in range(n)]+D[i]+[F(a[i])] for i in range(n)]
    z=[]; r=0
    for j in range(2*n):
        p=next((i for i in range(r,2*n) if Q[i][j]),None)
        if p is None: continue
        Q[r],Q[p]=Q[p],Q[r]
        g=Q[r][j]; Q[r]=[x/g for x in Q[r]]
        for u in range(2*n):
            if u!=r and Q[u][j]:
                g=Q[u][j]; Q[u]=[x-g*y for x,y in zip(Q[u],Q[r])]
        z.append(j); r+=1
    assert not any(row[-1] or any(row[:-1]) for row in Q[r:])
    out=[F(0)]*(2*n)
    for i,j in enumerate(z): out[j]=Q[i][-1]
    assert all(sum(M[i][j]*out[j] for j in range(n))==out[i] for i in range(n))
    return out[:n]

def inflate(row,S,k):
    for _ in range(k): row=tuple(y for x in row for y in S[x])
    return row
def pair_model(S):
    b=len(S[0]); pairs=list(product(range(len(S)),repeat=2))
    P=[]
    for a,c in pairs:
        D=S[a]+S[c]
        cnt=Counter(zip(D[:b],D[1:b+1]))
        P.append([F(cnt[x],b) for x in pairs])
    vals=[project(P,[int(i==j) for j in range(len(P))])[0] for i in range(len(P))]
    assert sum(vals)==1 and all(w>=0 for w in vals)
    assert vals==[sum(vals[i]*P[i][j] for i in range(len(P))) for j in range(len(P))]
    return list(zip(pairs,vals))
def word_model(n,S,pair):
    b=len(S[0]); k=0
    while b**k<n: k+=1
    Z={}
    for pair2,mu in pair:
        if not mu:continue
        w=inflate(pair2,S,k)
        for i in range(b**k):
            x=w[i:i+n]
            Z[x]=Z.get(x,F(0))+mu/b**k
    assert sum(Z.values())==1
    return Z
def Eval(i,j,n,k,b,T,A):
    q=0
    for _ in range(k):
        q=T[q][A[i%b,j%b,n%b]]
        i//=b;j//=b;n//=b
    assert not (i or j or n)
    return q
def count_vect(i,n,k,b,T,A,cap=None):
    c=[1]+[0]*(len(T)-1)
    for _ in range(k):
        d=[0]*len(T)
        for q,v in enumerate(c):
            if v:
                for j in range(b):
                    p=T[q][A[i%b,j,n%b]]
                    d[p]+=v
        if cap is not None: d=[min(cap,x) for x in d]
        c=d;i//=b;n//=b
    assert not (i or n)
    return c

assert project([[F(0),F(1)],[F(1),F(0)]],[0,1])==[F(1,2)]*2
assert project([[F(1),F(0),F(0)],[F(0),F(1),F(0)],[F(1,3),F(2,3),F(0)]],[1,0,0])==[F(1),F(0),F(1,3)]

from random import Random
rng=Random(15431)
sigs=[((0,1),(1,0)),((0,1),(0,0)),((0,1,1),(0,1,0))]
tuplechecks=weighted=recap=0
counts=[]
for S in sigs:
    b=len(S[0]); pairs=pair_model(S)
    A,T,a,raw=mismatch_dfa(S,0)
    counts.append((raw,len(T)))
    A={x:i for i,x in enumerate(A)}
    P=[]
    for row in T:
        c=Counter(row[A[0,z,0]] for z in range(b))
        P.append([F(c[j],b) for j in range(len(T))])
    v=project(P,a)
    assert all(F(0)<=x<=F(1) for x in v)
    L=12
    u=inflate((0,),S,L)
    for _ in range(600):
        i,j,n=(rng.randrange(300),rng.randrange(300),rng.randrange(80))
        k=1
        while b**k<=max(i,j,n): k+=1
        hit=u[i:i+n]==u[j:j+n]
        assert bool(a[Eval(i,j,n,k,b,T,A)])==hit
        assert bool(a[Eval(i,j,n,k+2,b,T,A)])==hit
        tuplechecks+=1
    for j,n in enumerate(list(range(1,41))+[47,64,78,89,103,125,180]):
        D=word_model(n,S,pairs)
        for i in [0,1,7,min(8*n,350),rng.randrange(4*n+3)]:
            mu=D[u[i:i+n]]
            k=1
            while not max(i,n)<b**k: k+=1
            for kk in (k,k+1,k+2):
                c=count_vect(i,n,kk,b,T,A)
                w=sum(x*y for x,y in zip(c,v))
                assert w==mu*b**kk
                weighted+=1
                bound=int(w/min(x for x in v if x))+1
                g=count_vect(i,n,kk,b,T,A,bound)
                assert g==[min(bound,x) for x in c]
                assert sum(x*y for x,y in zip(g,v))==w
                recap+=1
print("raw and minimal equality-automaton states:",counts)
print("exact equality tuples / Cesaro-weighted factor frequencies / truncated calculations:",tuplechecks,weighted,recap)
