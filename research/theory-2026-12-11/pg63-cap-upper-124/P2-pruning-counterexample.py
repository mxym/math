#!/usr/bin/env python3
"""Standalone counterexample to the P2-loss pruning lemma, not a large-cap counterexample."""
from itertools import product, combinations
from collections import defaultdict

assert __debug__
F=range(3)
def sc(s,x): return tuple(s*a%3 for a in x)
def add(x,y,s=1): return tuple((a+s*b)%3 for a,b in zip(x,y))
def canon(x): return sc(next(a for a in x if a),x)
def proj(d): return [x for x in product(F,repeat=d) if any(x) and next(a for a in x if a)==1]
def support(x): return ''.join(str(i+1) for i,a in enumerate(x) if a)
T=set("123 124 245 345 135 146 156 236 256 346".split())
hill=[x for x in proj(6) if support(x) in T or all(x) and x.count(1)%2==0]
assert len(hill)==56
delta={canon(x[:-1]) for x in hill if x[-1]==0}
A=sorted({sc(x[-1],x[:-1]) for x in hill if x[-1]})
assert len(delta)==20 and len(A)==36
S=R={16}
assert A[16]==(1,1,1,1,1)
P=defaultdict(list)
for i,x in enumerate(A):
    for j,y in enumerate(A): P[add(x,y)].append((i,j))
assert len(P)==243
pos=tuple(sorted(z for z,ps in P.items() if all(i in R or j in S for i,j in ps)))
expected=((0,0,2,2,2),(0,2,0,2,2),(2,0,2,0,2),(2,2,0,2,0),(2,2,2,0,0),(2,2,2,2,2))
assert pos==expected
assert all(canon(add(x,y,-1)) not in delta and sc(2,add(x,y)) not in pos for x,y in combinations(pos,2))
edges=[]
for p,L in P.items():
    if len(L)!=2: continue
    (i,j),Q=L;assert (j,i)==Q and i!=j
    req={v for u,v in L if u not in R}
    if req<=S:edges.append((i,j,p))
assert {j if i==16 else i for i,j,p in edges}=={17,18,21,30,32}
assert len(edges)==5
assert all(canon(add(A[i],A[j],-1)) not in delta for i,j,p in edges)
used=set();loss=0
for i,j,_ in edges:
    if not used.intersection((i,j)):
        used.update((i,j));loss+=1
assert loss==1
assert len(pos)-loss==5 and len(pos)==6
i,j,p=edges[0]
assert p in pos and sum(sc(2,A[k]) in pos for k in (i,j))==1
print('R=S={16}; old P2-marked capacity five, actual compatible positive cap six')
print(pos)
print('five eligible centers, one greedy false loss:',edges)
print('This only disproves a local pruning rule, not any proposed final bound.')
