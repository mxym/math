#!/usr/bin/env python3
"""Exact comparison of mass-interleaving dynamic programs with brute force."""
from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement, product
from random import Random

def sign(a):
    return (a>0)-(a<0)

def scan(order):
    pref=0
    S=[]
    for a in order:
        pref+=a
        if pref:
            S.append(sign(pref))
    assert pref==0
    return sum(x!=y for x,y in zip(S,S[1:]))

def exhaust(a,b):
    C=Counter(a)+Counter(-x for x in b)
    vals=tuple(C); count=[C[x] for x in vals]
    n=sum(count); out=[]
    def rec(prefix):
        if len(prefix)==n:
            out.append(scan(prefix))
            return
        for i,x in enumerate(vals):
            if count[i]:
                count[i]-=1
                rec(prefix+[x])
                count[i]+=1
    rec([])
    return max(out),len(out)

def dp(a,b):
    vals=sorted(set(a+b)); ca=tuple(a.count(x) for x in vals)
    cb=tuple(b.count(x) for x in vals)
    zero=(0,)*len(vals)
    @lru_cache(None)
    def R(A,B,old):
        s=sign(sum(x*(i-j) for x,i,j in zip(vals,A,B)))
        add=int(s!=0 and old!=0 and s!=old)
        t=s or old
        paths=[0]
        for i in range(len(vals)):
            if A[i]<ca[i]:
                paths.append(R(A[:i]+(A[i]+1,)+A[i+1:],B,t))
            if B[i]<cb[i]:
                paths.append(R(A,B[:i]+(B[i]+1,)+B[i+1:],t))
        return add+max(paths)
    return R(zero,zero,0)

rosters = [tuple(s) for k in range(1,5) for s in combinations_with_replacement(range(1,4),k)]
panels=words=0
for a in rosters:
    for b in rosters:
        if sum(a)!=sum(b) or len(a)+len(b)>7 and a!=b:
            continue
        r,n=exhaust(a,b)
        assert dp(a,b)==r
        words+=n;panels+=1

assert dp((2,2,2),(3,3))==3
assert dp((2,2,2),(2,2,2))==2 and dp((3,3),(3,3))==1
boundaries=1
for a,b in product(range(1,9),repeat=2):
    if a<b:
        assert 1+dp((a,a,b,b),(a,a,b,b))==(7 if b<2*a else 6)
        boundaries+=1
for k in range(1,11):
    assert 1+dp((1,)*k,(1,)*k)==k
    rs=(1,)+(2,)*(k-1)
    assert 1+dp(rs,rs)==2*k-1
    boundaries+=2

rng=Random(711)
placements=0
for k in range(2,7):
    for _ in range(20):
        ws=tuple(sorted(rng.randrange(1,5) for _ in range(k)))
        chosen=[rng.randrange(7) for _ in range(2*k)]
        order=sorted(zip(chosen,ws+tuple(-x for x in ws)),key=lambda z:z[0])
        s=0; real=[]
        for i,(x,w) in enumerate(order):
            s+=w
            if s and (i==len(order)-1 or order[i+1][0]>x):
                real.append(sign(s))
        assert sum(x!=y for x,y in zip(real,real[1:]))<=dp(ws,ws)
        placements+=1
print(f"Signed roster pairs / brute words / wall and endpoint panels / tied placements: {panels} / {words} / {boundaries} / {placements}")
