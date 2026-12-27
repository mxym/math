"""Fivefold 020 cap height bound and its true-024 incidence price. Standard library."""
from itertools import combinations, product
from collections import Counter
R=[53,77,83,106,154,166,169,212]
N=[m<<8 for m in R]+[sum(((a>>i)&1)<<j for j,a in enumerate(R))for i in range(8)]
def bits(x):return [i for i in range(16)if x>>i&1]
def adj(i,j):return N[i]>>j&1
H=Counter()
for p,r in combinations(range(8),2):
 b=bits(N[p]&N[r])
 if len(b)!=2:continue
 Q=[p,b[0],r,b[1]];M=sum(1<<i for i in Q)
 dark=sum(1<<i for i in range(16)if not(M>>i&1 or M&N[i]))
 I=sum(adj(i,j)for i,j in combinations(bits(dark),2))
 for u,v in zip(Q,Q[1:]+Q[:1]):
  a=bits(N[u]&~M);c=bits(N[v]&~M);assert len(a)==len(c)==2
  mat=[(i,j)for i in a for j in c if adj(i,j)]
  if len(mat)==2:continue
  assert len(mat)==1;x,y=mat[0]
  j,=set(a)-{x};k,=set(c)-{y}
  t=tuple((N[i]&dark).bit_count()for i in (x,y,j,k))
  H[I,t]+=1
assert H=={(2,(1,1,2,2)):24,(3,(1,1,2,2)):8}
# Recheck the elementary pairwise blind-neighbor counting (a conservative relaxation)
bank=set();n=0
for lo,hi in product((0,1),repeat=2): # opposite edge cap pairs 0,2; 1,3
 paired=(lo,hi,lo,hi);p=lo+hi
 for h in product((2,3),repeat=4):
  t=h.count(3);Bextra=5-t # B<=9-t, Q already four
  if t<p:continue # t>=p by t024+p=h3
  requirements=[None if u==2 else (1+(h[(i+2)%4]-1 if paired[i] else 2))for i,u in enumerate(h)]
  if any(v is not None and v>Bextra for v in requirements):continue
  possible=True
  for i,j in combinations(range(4),2):
   if h[i]!=3 or h[j]!=3:continue
   orig=1 if (i-j)%2 else 0
   lam=1 if (j-i)%4==2 and paired[i] else 2
   if orig+max(0,requirements[i]+requirements[j]-Bextra)>lam:possible=False
  if not possible:continue
  bank.add((p,t,t-p));n+=1
assert bank=={(0,0,0),(0,1,1),(1,1,0),(2,2,0)}
print('PASS all 20 physical core squares; 32 eligible edge slots have both private singletons at dark height>=2.')
print('PASS cap/height/root-codegree relaxation:',sorted(bank),'patterns:',n)
