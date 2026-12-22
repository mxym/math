#!/usr/bin/env python3
"""Exact standard-library replay of the small even-degree support classification."""
from collections import Counter
from itertools import combinations, permutations

R=((0,1),(0,2),(0,3),(0,4),(0,5),(0,6),(0,7),
   (1,2),(1,3),(1,4),(1,5),(1,6),(1,7),
   (2,3),(2,4),(2,5),(2,6),(2,7),
   (3,4),(3,5),(3,6),(3,7),(4,5),(4,6),(4,7),(5,6),(5,7),(6,7))
REPS=(0,8190,841824,850149,4185720,48675320)
WANT=(1,28,315,2520,35,840)
def leg(c,t):
    c=abs(c)
    if t<11*c or (t-c)%2:
        return False
    if c==0: return t==0 or t>=14 and t not in (14,16,18,20,24)
    if c==1: return t>=21 and t not in (21,27)
    if c==2: return t not in (26,28)
    if c==3: return t!=37
    return True

def vals(n):
    edges=tuple(combinations(range(n-1),2))
    A=[0]*n
    masks=[(u,u.bit_count(),tuple(i for i in range(n) if (u>>i)&1))
           for u in range(1<<n) if u.bit_count()<=n//2]
    oks={}
    for e in range(n*(n-1)//2+1):
        tab=set()
        for h in range(n//2+1):
            s=n-2*h
            f=(s+4)//9
            for cut in range(0,e+1,2):
                t2=7*(n-e+2*cut)+4*s*s
                if t2%2==0 and leg(s-9*f,t2//2-22*f*s+99*f*f):
                    tab.add((h,cut))
        if (0,0) in tab:
            oks[e]=tab
    good=set();hist=Counter()
    prev=0
    cross=[1<<i for i in range(n)]
    for step in range(1<<len(edges)):
        mask=step^(step>>1)
        if step:
            i,j=edges[(prev^mask).bit_length()-1]
            A[i]^=cross[j]+cross[-1]
            A[j]^=cross[i]+cross[-1]
            A[-1]^=cross[i]+cross[j]
        prev=mask
        e=sum(x.bit_count() for x in A)//2
        ok=oks.get(e)
        if ok is None:
            continue
        if any((r,sum((A[i]&~m).bit_count() for i in indices)) not in ok
               for m,r,indices in masks):
            continue
        if n>=5 and any(all((A[i]&m).bit_count()==4 for i in indices)
                        for indices in combinations(range(n),5)
                        for m in [sum(cross[i] for i in indices)]):
            continue
        hist[e]+=1
        good.add(sum(1<<i for i,(x,y) in enumerate(combinations(range(n),2))
                     if (A[x]>>y)&1))
    return good,hist

for n in range(3,9):
    good,hist=vals(n)
    print(n,len(good),sorted(hist.items()),flush=True)
    if n in (3,4,5,7):assert not good
    if n==6:assert hist=={6:10}
    if n==8:
        assert hist=={0:1,8:315,12:2548,16:875}
        for r,w in zip(REPS,WANT):
            assert r in good
            T=[(i,j) for k,(i,j) in enumerate(R) if (r>>k)&1]
            index={ij:1<<k for k,ij in enumerate(R)}
            orb={sum(index[tuple(sorted((p[i],p[j])))] for i,j in T)
                 for p in permutations(range(8))}
            assert len(orb)==w and orb<=good
            good-=orb
        assert not good
print('PASS: all relation shapes through eight labels')
