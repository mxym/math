#!/usr/bin/env python3
from collections import Counter, defaultdict, deque
from itertools import product
from random import Random

def all_words(G,cond,limit,start=0):
    nxt=[((),start)]
    for n in range(limit+1):
        yield [(u,v) for u,v in nxt if v in cond]
        nxt=[(u+(a,),w) for u,v in nxt for a,w in G[v].items()]

def follow(G,u,start=0):
    v=start; edges=[]
    for a in u:
        w=G[v][a]
        edges.append((v,a,w));v=w
    return edges,v

def reserved_sort(G,u,start=0):
    E,end=follow(G,u,start)
    L=[[] for _ in G]
    for v,a,w in E:L[v].append((a,w))
    seen={};pos=[0]*len(G)
    for v,l in enumerate(L):
        if l:
            seen[v]=l[-1][1]
            L[v]=sorted(l[:-1])+[l[-1]]
    for v in seen:
        q=v
        for k in range(len(G)):
            if q==end:break
            q=seen[q]
        assert q==end
    out=[];v=start
    while pos[v]<len(L[v]):
        a,w=L[v][pos[v]];pos[v]+=1
        out.append(a);v=w
    assert tuple(out)<=u and v==end and len(out)==len(u)
    assert Counter(follow(G,out,start)[0])==Counter(E)
    return tuple(out)

def local_order(G,u):
    L=[[] for _ in G]
    for v,a,w in follow(G,u)[0]:L[v].append(a)
    return all(x[:-1]==sorted(x[:-1]) for x in L)

rng=Random(24899)
gg=cc=ww=ff=ss=0
for _ in range(100):
    d=rng.randrange(1,5);M=rng.randrange(1,4)
    G=[{a:rng.randrange(d) for a in range(M) if rng.randrange(5)!=0} for i in range(d)]
    F={i for i in range(d) if rng.randrange(2)}
    edgeweights={(v,a,w):(rng.randint(-5,8),rng.randrange(-2,3)) for v in range(d) for a,w in G[v].items()}
    for accepted in all_words(G,F,7):
        C={}; Q=defaultdict(list)
        for u,v in accepted:
            Es=follow(G,u)[0]; count=tuple(sorted(Counter(Es).items()))
            out=reserved_sort(G,u)
            assert local_order(G,out)
            C[count]=min(C.get(count,u),u)
            wt=tuple(sum(edgeweights[e][j] for e in Es) for j in range(2))
            Q[wt].append(u);ww+=1
        assert all(local_order(G,u) for u in C.values());cc+=len(C)
        for wt,words in Q.items():
            L=sorted(words);F0=[w for w in L if local_order(G,w)]
            assert F0 and F0[0]==L[0];ff+=1
            for u,v in zip(L,L[1:]):
                j=max(next(i for i in range(len(w)) if w[i]!=u[i]) for w in L if w>u)
                E=[w for w in L if w[:j]==u[:j] and w[j]>u[j]]
                assert min(E)==v;ss+=1
    gg+=1
print("fixed graphs / exact transition classes / queue replays / additive fibres / successors:",gg,cc,ww,ff,ss)
