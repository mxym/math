#!/usr/bin/env python3
"""Finite support-face and margin-completion checks."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import prod

def support(k,mask):
    adj=[[] for _ in range(2*k)]
    edges=[]
    for i,j in product(range(k),repeat=2):
        if (mask>>(i*k+j))&1:
            adj[i].append(j+k)
            adj[j+k].append(i)
            edges.append((i,j))
    if any(not a for a in adj):
        return None
    out=[]
    unseen=set(range(2*k))
    while unseen:
        w=min(unseen)
        q=[w]
        unseen.remove(w)
        seen=[]
        while q:
            x=q.pop()
            seen.append(x)
            for y in adj[x]:
                if y in unseen:
                    q.append(y)
                    unseen.remove(y)
        out.append((sum(x<k for x in seen),sum(x>=k for x in seen)))
    return edges,out

def rank(rows):
    pivots={}
    for row in rows:
        v=list(map(Fraction,row))
        for i,c in sorted(pivots.items()):
            if v[i]:
                a=v[i]
                v=[x-a*y for x,y in zip(v,c)]
        i=next((i for i,x in enumerate(v) if x),None)
        if i is not None:
            pivots[i]=[x/v[i] for x in v]
    return len(pivots)

def faces():
    result=[]
    for k in (2,3,4):
        count=critical=allranks=0
        for mask in range(1,1<<(k*k)):
            f=support(k,mask)
            if f is None:
                continue
            E,C=f
            c=len(C)
            s=k*k-len(E)
            cross=k*k-sum(a*b for a,b in C)
            codim=s-c+1
            assert s>=cross>=(c-1)*(2*k-c)>=k*(c-1)
            if k<=3:
                R=rank([[int(x==i or x==j+k) for x in range(2*k)] for i,j in E])
                assert R==2*k-c
                allranks+=1
            if s:
                assert k*codim>=(k-1)*s
                if k*codim==(k-1)*s:
                    assert c==k and all(P==(1,1) for P in C)
                    critical+=1
            count+=1
        result.append((k,count,critical,allranks))
    return result

def small_rows(k,h):
    return [u for u in product(range(h+1),repeat=k) if sum(u)<=h]

def complete(B,H):
    k=len(H)
    R=[h-sum(row) for h,row in zip(H,B)]
    C=[h-sum(col) for h,col in zip(H,zip(*B))]
    S=sum(R)
    assert S==sum(C) and min(R+C)>=0
    answer=[]
    for i in range(k):
        row=[]
        for j in range(k):
            a=min(R[i],C[j])
            row.append(B[i][j]+a)
            R[i]-=a
            C[j]-=a
        answer.append(tuple(row))
    assert not any(R+C)
    B1=tuple(answer)
    assert tuple(map(sum,B1))==tuple(map(sum,zip(*B1)))==H
    assert sum(sum(y-x for x,y in zip(a,b)) for a,b in zip(B,B1))==S
    num=prod(1+y for row in B1 for y in row)
    den=prod(1+x for row in B for x in row)
    assert num<=den*(S+1)**(k*k)
    return B1,S

def completion():
    result=[]
    for H in ((1,4),(2,3),(1,2,3),(2,2,2),(1,1,2,2)):
        k=len(H)
        G=Counter()
        for B in product(*(small_rows(k,h) for h in H)):
            if any(sum(col)>h for col,h in zip(zip(*B),H)):
                continue
            G[complete(B,H)]+=1
        for (B,S),r in G.items():
            assert r<=(S+1)**(k*k)
        result.append((H,sum(G.values()),len(G),max(G.values())))
    return result

if __name__=="__main__":
    print("support graph counts, logarithmic vertices and incidence ranks:",faces())
    print("exact margin completion and slack-panel counts:",completion())
