"""Exact full-law and moment-kernel checks on finite periodic chains."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import gcd
from random import Random
from sympy import Matrix, ones, zeros

def chain(blocks):
    sizes=[len(B) for B in blocks]
    cuts=[0]
    for m in sizes: cuts.append(cuts[-1]+m)
    d=cuts[-1]; q=len(blocks)
    P=zeros(d)
    for a,B in enumerate(blocks):
        b=(a+1)%q
        for i,row in enumerate(B):
            for j,c in enumerate(row):
                P[cuts[a]+i,cuts[b]+j]=Q(c,sum(row))
    return P,[tuple(range(cuts[a],cuts[a+1])) for a in range(q)]

def exact_period(P):
    d=P.rows; depth={0:0}; todo=[0]
    for i in todo:
        for j in range(d):
            if P[i,j] and j not in depth:
                depth[j]=depth[i]+1; todo.append(j)
    if len(depth)!=d: return None
    pre={0}; todo=[0]
    for j in todo:
        for i in range(d):
            if P[i,j] and i not in pre:
                pre.add(i); todo.append(i)
    if len(pre)!=d: return None
    return gcd(*(depth[i]+1-depth[j] for i in range(d) for j in range(d) if P[i,j]))

def stationary(P):
    k=(P.T-Matrix.eye(P.rows)).nullspace()
    assert len(k)==1
    return k[0]/sum(k[0])

def counts(P,n):
    d=P.rows; out={}
    edges=[[(j,Q(P[i,j])) for j in range(d) if P[i,j]] for i in range(d)]
    for u in range(d):
        v=[0]*d; v[u]=1
        now={(tuple(v),u):Q(1)}
        for _ in range(n-1):
            nxt=defaultdict(Q)
            for (c,i),p in now.items():
                for j,w in edges[i]:
                    v=list(c); v[j]+=1
                    nxt[tuple(v),j]+=p*w
            now=nxt
        for (c,_),p in now.items():
            out.setdefault(c,[Q(0)]*d)[u]+=p
    return out

J=[[1,1],[1,1]]; T=[[3,1],[1,3]]; I=[[1,0],[0,1]]
fixtures=[
 ([T],0),([[[1]]],0),
 ([[[1]]]*4,4),([J,J,J],3),([T,T,T],0),
 ([T,T,I],2),([T,T],2),([T,[[5,1],[2,4]]],0),
 ([[[1,1,1]]*3,
   [[4,2,3],[2,4,3],[3,3,3]],[[4,2,3],[4,2,3],[1,5,3]]],1),
]
rr=Random(282146)
panels=[(chain(B),r) for B,r in fixtures]
for sizes in [(1,1,2),(1,2,2),(2,2,2),(1,2,1,2),(2,2),(2,3)]:
    q=len(sizes)
    for _ in range(12):
        B=[]
        for i,m in enumerate(sizes):
            a=[]
            for v in range(m):
                row=[rr.randrange(4) for _ in range(sizes[(i+1)%q])]
                if not sum(row): row[rr.randrange(len(row))]=1
                a.append(row)
            B.append(a)
        panels.append((chain(B),None))

cases=checks=coeffs=second=0; kinds=set()
for (P,C),known in panels:
    q=len(C); d=P.rows
    if exact_period(P)!=q: continue
    pi=stationary(P); A=P**(q-1)
    R=[a for a in range(q) if q>1 and all(pi[i]*P[i,j]==pi[j]*A[j,i]
                for i,j in product(C[(a-1)%q],C[a]))]
    if known is not None: assert len(R)==known
    kinds.add(len(R)); cases+=1
    for n in sorted({1,q,2*q,2*q+1,q+2}):
        tab=counts(P,n); coeffs+=len(tab); checks+=1
        A0=Matrix(list(tab.values()))
        W=Matrix([[sum(c[i]*v[j] for c,v in tab.items()) for j in range(d)] for i in range(d)])
        if n%q:
            def factor(c,a):
                return sum(c[i] for i in C[a])*sum(c[i] for i in C[(a-1)%q])
            Q2=Matrix([[sum(factor(c,a)*v[j] for c,v in tab.items())
                        for j in range(d)] for a in range(q)])
        else:
            pairs={(i,j) for a in range(q) for i,j in product(C[(a-1)%q],C[a])}
            Q2=Matrix([[sum(c[i]*c[j]*v[l] for c,v in tab.items()) for l in range(d)]
                          for i,j in sorted(pairs)])
        assert W.rank()==d-gcd(q,n)+1
        expected=d-(0 if n%q else max(0,len(R)-1))
        assert A0.rank()==expected and W.col_join(Q2).rank()==expected
        second+=Q2.rows
        if not n%q and len(R)>1:
            for a in R[1:]:
                x=Matrix([pi[i]*(int(i in C[a])-int(i in C[R[0]])) for i in range(d)])
                assert A0*x==zeros(A0.rows,1)
assert {0,1,2,3,4}<=kinds
print("Periodic fixtures / horizons / exact law cells / checked second products:",cases,checks,coeffs,second)
print("Reversible-cut cardinalities:",sorted(kinds))
