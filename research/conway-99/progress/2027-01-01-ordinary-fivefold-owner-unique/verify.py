#!/usr/bin/env python3
"""Enumerate five columns in the F7 complement of one complete quintet."""
from itertools import product
from collections import Counter
def dot(a,b): return sum(x*y for x,y in zip(a,b))
V=[]
for v in product((-4,-2,-1,0,1,2,4),repeat=5):
    if sum(v)!=4: continue
    q=1-3*dot(v,v)
    for a in range(7):
        if (a*a-q)%7==0:V.append((v,a))
assert Counter(a for v,a in V)==dict(enumerate((210,100,90,25,25,90,100)))
nb=[0]*len(V)
for i,(v,a) in enumerate(V):
    for j in range(i+1,len(V)):
        w,b=V[j]
        if (3*dot(v,w)+a*b-3)%7==0:nb[i]|=1<<j
# Distinct lifted columns: an equal column has inner product 16, not 4, modulo 7.
res=Counter();hist=Counter()
def rec(ch,right,rs):
    k=5-len(ch)
    if not k:
        if rs!=(4,)*5:return
        assert sum(V[i][1] for i in ch)%7==0
        res[sum(max(0,-x) for i in ch for x in V[i][0])]+=1
        hist[tuple(sorted(x for i in ch for x in V[i][0]))]+=1
        return
    if right.bit_count()<k or max(abs(4-x)for x in rs)>4*k:return
    while right:
        b=right&-right;right^=b;i=b.bit_length()-1
        rec(ch+(i,),right&nb[i],tuple(x+y for x,y in zip(rs,V[i][0])))
rec((),(1<<len(V))-1,(0,)*5)
print('lifted columns:',len(V),' real row and column sum four / five-cliques:',sum(res.values()))
print('negative mass:',dict(sorted(res.items())))
print('signed spectra:',[(sorted(Counter(s).items()),n)for s,n in sorted(hist.items())])
assert res=={16:60,20:24}
print('PASS: every prospective second pencil needs at least 32 private common wing points; a cap must still meet the other square.')
