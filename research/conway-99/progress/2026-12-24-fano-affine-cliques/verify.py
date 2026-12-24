#!/usr/bin/env python3
"""Exact finite-geometry bounds for genuine Fano lines. Zhang, Yongxian.
No dependency beyond the standard library. The upper bound is a complete
coloring-bounded clique search, and a maximizing clique is checked directly.
"""
from itertools import product
from collections import Counter

def q(x):
    return (x[-2]**2+x[-1]**2+(x[0]*x[1] if len(x)==4 else 0))%7

def distance(u,v):
    return q(tuple(a-b for a,b in zip(u,v)))

def rooted_domain(dim,allowed):
    pts=list(product(range(7),repeat=dim))
    zero=(0,)*dim
    edge=(1,1,0,0) if dim==4 else (1,0)
    assert q(edge)==1
    # Any edge may be translated and mapped to this one by a sum/difference
    # reflection after a similarity preserving the chosen distance set.
    C=[x for x in pts if distance(x,zero)in allowed and distance(x,edge)in allowed]
    def rows(C):
        return [sum(1<<j for j,b in enumerate(C)if distance(a,b)in allowed)for a in C]
    E=rows(C)
    idx=sorted(range(len(C)),key=lambda i:(E[i].bit_count(),i),reverse=True)
    C=[C[i]for i in idx];E=rows(C)
    best=[];nodes=0
    def search(P,S):
        nonlocal best,nodes
        nodes+=1
        if len(S)>len(best):best=S[:]
        if P.bit_count()+len(S)<=len(best):return
        # Greedily partition available vertices into independent color classes.
        left=P;colors=[];names=[];c=0
        while left:
            avail=left;c+=1
            while avail:
                b=avail&-avail;i=b.bit_length()-1;left^=b
                avail&=~(b|E[i]);colors.append(c);names.append(i)
        for j in range(len(names)-1,-1,-1):
            if colors[j]+len(S)<=len(best):return
            i=names[j];search(P&E[i],S+[i]);P^=1<<i
    search((1<<len(C))-1,[])
    witness=[zero,edge]+[C[i]for i in best]
    assert all(distance(a,b)in allowed for i,a in enumerate(witness)for b in witness[:i])
    print(dim,sorted(allowed),'common',len(C),'max affine',len(witness),'nodes',nodes)
    return len(witness)

def allpaley():
    pts=list(product(range(7),repeat=2));R={1,2,4}
    adj=[sum(1<<j for j,b in enumerate(pts)if distance(a,b)in R)for a in pts];hist=Counter()
    def walk(P,S):
        if len(S)>=2:
            a,b=map(pts.__getitem__,S[:2])
            line=all(((pts[k][0]-a[0])*(b[1]-a[1])-(pts[k][1]-a[1])*(b[0]-a[0]))%7==0 for k in S)
            hist[len(S),line]+=1
        while P:
            b=P&-P;j=b.bit_length()-1;P^=b;walk(P&adj[j],S+[j])
    walk((1<<49)-1,[])
    print('affine-order-49',sorted(hist.items()))
    assert hist=={(2,True):588,(3,False):1176,(3,True):980,(4,False):1470,(4,True):980,(5,False):294,(5,True):588,(6,True):196,(7,True):28}

assert {q(t)for t in product(range(7),repeat=2)}==set(range(7))
for dim,expected in [(4,(15,7,5)),(2,(7,4,2))]:
    v=tuple(rooted_domain(dim,D)for D in [{1,2,4},{1,6},{1}])
    assert v==expected,(v,expected)
allpaley()
