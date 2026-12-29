from itertools import combinations_with_replacement
from pathlib import Path
from json import loads

# 0/1 Fano shores, 2 blind, 3 bright
sp=[(0,0,0,2),(1,1,0,2)]+[(i,3,u,1 if u else 4) for i in (0,1) for u in (1,0)]+[(2,3,1,6),(2,3,0,9)]+[(3,i,u,1 if u else 4) for i in (0,1) for u in (-1,0)]+[(3,2,-1,6),(3,2,0,9),(3,3,1,1),(3,3,-1,1),(3,3,0,43)]
fg=((0,4,0,10),(4,0,0,10),(0,0,0,14),(1,1,3,9))
m=len(sp); ns=[r[3] for r in sp]
assert sum(ns)==99 and [sum(n for f,g,u,n in sp if u==v) for v in (1,-1)]==[9,9]
for dim in (0,1):
 assert [sum(r[3] for r in sp if r[dim]==i) for i in range(4)]==[7,7,15,70]
assert sorted(2+1+1+int(i==j) for i in (0,1) for j in (0,1))==[4,4,5,5]
def tailsums(j,dim,v):return sum(r[3] for r in sp[j:] if r[dim]==v)
tail=[[[tailsums(j,dim,i) for i in range(4)] for dim in range(2)] for j in range(m+1)]
def each(T):
 f,g,u,_=sp[T];C=[0]*m
 def rec(j,L,R,P,N):
  if any(n>cap for n,cap in zip(L,tail[j][0])) or any(n>cap for n,cap in zip(R,tail[j][1])):return
  if j==m:
   if P-N==-4*u:yield tuple(C)
   return
  a,b,v,z=sp[j];mx=min(z-int(T==j),L[a],R[b])
  if v*u>0:mx=0
  for x in range(mx+1):
   L[a]-=x;R[b]-=x;C[j]=x
   yield from rec(j+1,L,R,P+x*(v==1),N+x*(v==-1))
   L[a]+=x;R[b]+=x
 yield from rec(0,list(fg[f]),list(fg[g]),0,0)
keys=list(combinations_with_replacement(range(m),2)); rhs=ns.copy()
for i,j in keys:
 if i!=j:rhs.append(0)
 rhs.append(2*ns[i]*(ns[j]-(i==j)))
a=loads((Path(__file__).parent/'price.json').read_text())
assert len(a)==len(rhs)==306 and all(type(x)is int for x in a)
dot=lambda x,y:sum(p*q for p,q in zip(x,y))
assert dot(a,rhs)==-28
counts=[];mi=None
for t in range(m):
 n=0
 for d in each(t):
  w=[int(t==i) for i in range(m)]
  for i,j in keys:
   if i!=j:w.append(int(t==i)*d[j]-int(t==j)*d[i])
   w.append(d[i]*(d[j]-int(i==j))+int(t==i)*d[j])
  score=dot(a,w);assert score>=0
  n+=1;mi=score if mi is None else min(mi,score)
 counts.append(n)
assert counts==[18,18,10,27,10,27,7,5,10,27,10,27,7,5,14,14,314]
assert sum(counts)==550 and mi==0
print('PASS two orientations: light endpoints 5/4, 17 heavy classes, 550 complete rows, 306 weights, minimum',mi,'RHS',dot(a,rhs),'P7<=N, residual disjoint',1027-500,885-550)
