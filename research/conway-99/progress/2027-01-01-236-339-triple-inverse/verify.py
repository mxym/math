"""Exact arithmetic and local-label verification, not a simulated SRG."""
from itertools import combinations,permutations
from collections import Counter
V=range(5)
def station(k,e):return 21*k+2*k*k-14*e
def delta(n,q,y):return n+23+2*(7*y+2*q)
for a in (3,4):
 for j in range(a*(a-1)//2+1):
  K=a+1;dot=11*a+4
  n=station(K,a+j)+36-2*dot
  assert n==(36 if a==3 else 39)-14*j
  if j>0:
   assert n<11*(K-2) or (a==3 and j==1 and n==22)
assert delta(36,2,-2)==39 and delta(36,2,-3)==25 and delta(36,2,-4)==11
assert 39==3*11+3*2
base=[(0,1),(1,2),(2,3),(2,4)]
for p in permutations(V):
 w,x,t,y,z=p
 graph=[set() for i in V]
 def edge(a,b):
  graph[a].add(b);graph[b].add(a)
 for a,b in base:edge(p[a],p[b])
 PY={w:1,x:0,t:0,y:1,z:1};YI={w:1,x:1,t:0,y:1,z:1}
 types=[];neg=[]
 def add(tags,pol):
  i=len(graph);graph.append(set())
  for j in tags:edge(i,j)
  types.append(len(tags));neg.append(pol)
 core=[s.copy() for s in graph]
 for i,j in combinations(V,2):
  rem=2-(i in core[j])-len(core[i]&core[j])
  assert rem in (1,2)
  for _ in range(rem):add([i,j],-1)
 assert len(types)==12
 for i in V:
  left=14-len(graph[i]);need=4*PY[i]+6+sum(PY[j]==1 for j in core[i])-len(graph[i]-core[i])
  assert 0<=need<=left
  for k in range(left):add([i],-int(k<need))
 for k in range(44):add([],-int(k<3))
 assert len(graph)==99 and Counter(zip(types,neg))=={(0,-1):3,(0,0):41,(1,-1):21,(1,0):17,(2,-1):12}
 P=[PY[i] for i in V]+neg;Y=[3*(i<5)-len(graph[i]&set(V))-v for i,v in enumerate(P)]
 assert Y[:5]==[YI[i] for i in V] and set(Y)=={-1,0,1}
 for F,q,n in ((Y,2,36),(P,3,39)):
  assert sum(F)==-11*q and sum(v*v for v in F)==n
  assert all(sum(F[j] for j in graph[i])==-4*F[i]-2*q for i in V)
 pplus=[i for i,v in enumerate(P) if v==1]
 def zero(a,b):return {j for j in graph[a]&graph[b] if P[j]==0}
 cand=[(a,b,zero(a,b)) for a,b in combinations(pplus,2) if zero(a,b)]
 assert len(cand)==1
 a,b,T=cand[0];assert {a,b}=={y,z} and T=={t}
 W,=set(pplus)-{a,b}
 assert W==w and zero(W,t)=={x}
 for mask in range(32):
  d=sum((mask>>i)&1 for i in V)
  for v in (-1,0):
   fy=-v-d
   assert (-1<=fy<=1)==(d<=1 or (d==2 and v==-1))
 assert station(5,4)==99 and sum(7*v+2*3 for v in PY.values())==51 and 99+39-2*51==36
print('PASS: both costs; 120 five-label permutations; all 120 × 64 exterior sign rows; 12/38/44 exact bins; unique recovery and reverse test.')
