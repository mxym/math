#!/usr/bin/env python3
"""Exact flag table, positive pair bases and compressed leading coefficient checks."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations
from math import comb, prod
from random import Random

def rref(a,n):
    a=[list(map(F,r)) for r in a]; piv=[]
    for j in range(n):
        p=next((i for i in range(len(piv),len(a)) if a[i][j]),None)
        if p is None: continue
        k=len(piv)
        a[p],a[k]=a[k],a[p]
        a[k]=[x/a[k][j] for x in a[k]]
        for i in range(len(a)):
            if i!=k:
                q=a[i][j]
                a[i]=[x-q*y for x,y in zip(a[i],a[k])]
        piv.append(j)
    return tuple(tuple(r) for r in a[:len(piv)]),piv
def span(a,n):
    return rref(a,n)[0]
def orth(a,n):
    rows,p=rref(a,n)
    out=[]
    for j in range(n):
        if j not in p:
            v=[F(0)]*n;v[j]=F(1)
            for i,r in zip(p,rows):v[i]=-r[j]
            out.append(tuple(v))
    return tuple(out)
def inter(a,b,n):
    return span(orth(orth(a,n)+orth(b,n),n),n)
def perm_sign(p):
    return (-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))
def det(M):
    return sum(perm_sign(p)*prod(M[i][p[i]] for i in range(len(M)))
               for p in permutations(range(len(M))))
def ind(i,j):
    return F(i==j)
def coord(v,b,n):
    _, piv=rref(b,n)
    assert len(piv)==n
    # Solve transpose columns by exact Cramer's rule.
    d=det(b)
    ans=[]
    for i in range(n):
        t=list(b);t[i]=v;ans.append(det(t)/d)
    return ans
def zero(n):
    return [[F(0) for _ in range(n)] for _ in range(n)]
def graded(terms,d,n):
    P=zero(n)
    for _,w,c,v in terms:
        for i in range(n):
            for j in range(n):
                if w==d[i]==d[j]:
                    P[i][j]+=c*v[i]*v[j]
    return P
def coefficient(G,C,grades,k):
    n=len(G)
    alpha=sorted(x for x in grades if x is not None)[k-1]
    a=sum(x is not None and x<alpha for x in grades)
    d=[None if x is None else 0 if x<alpha else 1 if x==alpha else 2 for x in grades]
    target=(k,2*(k-a))
    z=F(0)
    for p in permutations(range(n)):
        P={(0,0):F(perm_sign(p))}
        for i,j in enumerate(p):
            Q=defaultdict(F)
            for (u,v),f in P.items():
                Q[u,v]+=f*G[i][j]
                if d[i] is not None and d[j] is not None and u<target[0]:
                    b=v+d[i]+d[j]
                    if b<=target[1]:
                        Q[u+1,b]+=f*C[i][j]
            P=Q
        z+=P.get(target,0)
    return z/det(G)

rng=Random(213709)
panels=counts=entries=ties=0
for trial in range(32):
    n=2+trial%2
    group_sizes=[n+1,3,3]
    groups=[]
    rates=[]
    for c,m in enumerate(group_sizes):
        if c==0:
            X=[(0,)*n]+[tuple(int(i==j) for i in range(n)) for j in range(n)]
        else:
            X=[(0,)*n]
            while len(X)<m:
                x=tuple(rng.randrange(-2,3) for _ in range(n))
                if x not in X:X.append(x)
        groups.append([(x,rng.randrange(0,6),F(rng.randrange(1,6))) for x in X])
    E=[]
    for c,X in enumerate(groups):
        m=min(w for x,w,a in X);beta=sum(a for x,w,a in X if w==m)
        for (x,wx,ax),(y,wy,ay) in combinations(X,2):
            v=tuple(i-j for i,j in zip(x,y))
            E.append((c,wx+wy-m,ax*ay/beta,v))
    levels=sorted({w for _,w,_,_ in E})
    # Filtered pair cost gives the same span as simultaneous endpoint activation.
    for lev in levels:
        assert span([v for c,w,a,v in E if w<=lev],n)==span(
            [tuple(i-j for i,j in zip(x,y))
             for X in groups for (x,u,a),(y,v,b) in combinations(X,2) if max(u,v)<=lev],n)
    for A in (frozenset(),frozenset({1}),frozenset({1,2}),frozenset({0,1,2})):
        V=[span([v for c,w,a,v in E if w<=t],n) for t in levels]
        W=[span([v for c,w,a,v in E if w<=t and c in A],n) for t in levels]+[V[-1]]
        basis=[];u=[];v=[]
        for i,Fi in enumerate(V):
            for j,Fj in enumerate(W):
                I=inter(Fi,Fj,n)
                q=len(I)-(len(inter(V[i-1],Fj,n)) if i else 0)-(
                    len(inter(Fi,W[j-1],n)) if j else 0)+(
                    len(inter(V[i-1],W[j-1],n)) if i and j else 0)
                before=len(basis)
                for b in I:
                    if len(span(basis+[b],n))>len(basis):
                        basis.append(b);u.append(levels[i]);v.append(levels[j] if j<len(levels) else None)
                assert len(basis)-before==q
                entries+=1
        assert len(basis)==n
        gaps=[None if y is None else y-x for x,y in zip(u,v)]
        alpha=sorted(x for x in gaps if x is not None)
        ties+=len(set(alpha))<len(alpha)
        m=len(alpha)
        best=[None]*(m+1); coeff=[F(0)]*(m+1)
        for B in combinations(E,n):
            sq=det([x[3] for x in B])**2
            if not sq:continue
            t=sum(x[1] for x in B); nA=sum(x[0] in A for x in B)
            p=sq*prod(x[2] for x in B)
            for k in range(min(m,nA)+1):
                if best[k] is None or t<best[k]:
                    best[k]=t;coeff[k]=F(0)
                if t==best[k]:
                    coeff[k]+=p*comb(nA,k)
        assert best[0]==sum(u)
        Et=[(c,w,a,coord(z,basis,n)) for c,w,a,z in E]
        G0=graded(Et,u,n);C0=graded([e for e in Et if e[0] in A],v,n)
        for k in range(1,m+1):
            assert best[k]-best[0]==sum(alpha[:k])
            assert coefficient(G0,C0,gaps,k)==coeff[k]/coeff[0]
            counts+=1
        panels+=1
print("group panels / quota constants / flag entries / tied panels:",
      panels,counts,entries,ties)
