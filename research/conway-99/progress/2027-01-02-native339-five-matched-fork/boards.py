from itertools import product,combinations
from collections import Counter
import json,sys
pos=[0,2,4];neg=[1,3,5];blocks=list(product(pos,neg))
pidx={p:i for i,p in enumerate(blocks)}
def flip(m,a,b):return sum(1<<(2*(x^a)+(y^b)) for x,y in product((0,1),repeat=2)if m>>(2*x+y)&1)
aut=[[tuple((j,(v>>i)&1,(v>>k)&1)for j,(i,k)in enumerate(blocks))for v in range(64)]][0]
sg=[[flip(m,a,b) for a,b in product((0,1),repeat=2)]for m in range(16)]
forms=[[2*((f>>i)&1)+((f>>j)&1) for f in range(64)]for i,j in blocks]
def build(L):
 g=[0]*18
 def ed(i,j):g[i]|=1<<j;g[j]|=1<<i
 for i in range(6):
  ed(i,(i+1)%6);ed(i,6+2*i);ed(i,7+2*i)
  if i:ed(6+2*i,7+2*i)
 for k,(i,j)in enumerate(blocks):
  m=L[k]
  for u,v in product((0,1),repeat=2):
   if m>>(2*u+v)&1:ed(6+2*i+u,6+2*j+v)
 return g
def rec(L,stab):
 k=len(L)
 if k<9:
  i,j=blocks[k]
  if (i-j)%6==3:opts=[6,9]
  elif i:opts=[1,2,4,8,6,9]
  else: opts=[0,1,2,4,8,6,9]
  for m in opts:
   if any(sg[m][forms[k][f]]<m for f in stab):continue
   yield from rec(L+[m],[f for f in stab if sg[m][forms[k][f]]==m])
  return
 # shape has one broken group: reflect root i -> -i.
 rr=[L[pidx[((-i)%6,(-j)%6)]]for i,j in blocks]
 if any([sg[rr[h]][forms[h][f]]for h in range(9)]<L for f in range(64)):return
 g=build(L)
 if any((g[i]&g[j]).bit_count()+(g[i]>>j&1)>2 for i,j in combinations(range(18),2)):return
 for i in range(1,6):
  if any(all(g[u]&(3<<(6+2*j))==0 for j in [(i-1)%6,(i+1)%6])for u in [6+2*i,7+2*i]):return
  # each translated good 339 has ≤3 positives and no negative double on the core; its positive shore is independent since the opposite root cannot belong to a literal triangle.
  t=(1<<i)|(3<<(6+2*i));sgn=(-1)**i;w=[(-1)**j for j in range(6)]+[(-1)**j for j in range(6)for _ in range(2)]
  Z=[3*int(t>>v&1)-(t&g[v]).bit_count()-sgn*w[v] for v in range(18)]
  P=[v for v,x in enumerate(Z)if x==1];assert (i+3)%6 in P
  if len(P)>3 or any(g[u]>>v&1 for u,v in combinations(P,2)):return
 yield L,g
