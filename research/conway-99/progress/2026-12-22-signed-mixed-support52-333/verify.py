#!/usr/bin/env python3
from collections import Counter
from itertools import combinations_with_replacement
p=7
P=((9,-9,-6,6),(-6,-6,9,9),(6,-9,6,9),(-9,6,9,6))
Q=((25,-25,-1,1),(-1,-1,25,25),(-1,25,-1,-25),(25,-1,-25,-1))
R=((-4,0,-13,13),(0,-4,-13,-13),(13,13,4,0),(-13,13,0,4))
def cols(M):return [tuple(v%p for v in x)for x in zip(*M)]
def sc(a,m):return tuple(x*m%p for x in a)
def proj(a):
 return sc(a,pow(next(x for x in a if x),-1,p))
assert {sc(x,3)for x in cols(P)}<={sc(x,a)for x in cols(Q)for a in (1,-1)}
assert len({proj(x)for x in cols(P)+cols(R)})==8
V=[(t,sc(x,a))for t,M in zip('PQR',(P,Q,R))for x in cols(M)for a in (1,-1)]
assert len(V)==24
mode=Counter();trials=0
for I in combinations_with_replacement(range(24),3):
 trials+=1
 ss=[V[i]for i in I]
 z=[x for _,x in ss]
 if len({proj(x)for x in z})<3 or any(sum(y)%p for y in zip(*z)):continue
 mode[''.join(t for t,_ in ss)]+=1
assert trials==2600 # (24+3−1 choose 3)
assert mode==dict(PPQ=8,PPR=8,PRR=8,QRR=8)
W=[x for t,x in V if t=='Q'];n=0;trials=0
for I in combinations_with_replacement(range(8),4):
 trials+=1
 z=[W[i]for i in I]
 if any(sum(c)%p for c in zip(*z)):continue
 n+=1
 m=Counter(z)
 assert all(m[x]==m[sc(x,-1)]for x in W)
assert trials==330 and n==10
assert 16>5*3 and 14>5*2
print('PASS: 2,600 mixed triples; all four mode counts = 8; 330 pure Q quartets, 10 opposite pairs')
