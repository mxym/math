#!/usr/bin/env python3
"""Complete PG(3,3) 8-cap flag anchor for the N=126 max45 proof."""
from itertools import combinations,product,permutations
from collections import Counter
def norm(v):
 t=next(x for x in v if x);return tuple(x*t%3 for x in v)
def dot(x,y):return sum(a*b for a,b in zip(x,y))%3
V=list(product(range(3),repeat=4))
P=[v for v in V if next((x for x in v if x),0)==1]
Ix={p:i for i,p in enumerate(P)}
J0=((0,1,4,8,13,17,23,25),(0,1,4,8,13,17,23,27),(0,1,4,8,13,17,24,28))
F=[[0 if i==j else sum(1<<Ix[norm(tuple((a+s*b)%3 for a,b in zip(p,q)))] for s in (1,2)) for j,q in enumerate(P)] for i,p in enumerate(P)]
def rec(k,Q,B):
 if not k:return 1
 r=0
 while Q.bit_count()>=k:
  x=Q&-Q;Q^=x;i=x.bit_length()-1;U=Q
  for j in B:U&=~F[i][j]
  r+=rec(k-1,U,B+[i])
 return r
def mul(L,a):return tuple(sum(x[j]*v for x,v in zip(L,a))%3 for j in range(4))
def independent(L):return len({mul(L,a) for a in product(range(3),repeat=len(L))})==3**len(L)
S=list(J0);h0=[];weights=[]
for J in S:
 assert len(set(J))==8 and all(not (F[i][j]>>k&1) for i,j in combinations(J,2) for k in J)
 L=[P[i] for i in J]
 sp=tuple(sorted(Counter(sum(dot(v,x)==0 for x in L) for v in P).items()))
 h0.append(sp)
 B=next(w for w in combinations(L,4) if independent(w))
 I={mul(B,a):a for a in V}
 assert len(I)==81
 coords=[I[w] for w in L];Q=set(L)
 st=0
 for Y in permutations(L,4):
  for u in product((1,2),repeat=3):
   M=[Y[0]]+[tuple(b*x%3 for x in y) for b,y in zip(u,Y[1:])]
   if any((p:=mul(M,a))==(0,0,0,0) or norm(p) not in Q for a in coords):continue
   if len({norm(mul(M,a)) for a in coords})!=8:continue
   # L spans PG(3,3), so any endomorphism mapping L onto itself has full rank.
   st+=1
 g=80*78*72*54//2
 assert g%st==0
 weights.append(g//st)
assert len(set(h0))==3
cnt=rec(8,(1<<40)-1,[])
assert sum(weights)==cnt
print('Exact 8-cap coverage on PG(3,3)',cnt,weights,h0)
