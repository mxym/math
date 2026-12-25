from three import *
from collections import defaultdict
from itertools import combinations
def poss(rep):
 ss,F=bare(*rep);A,L,R,C,labs=geo(rep)
 S=[frozenset(x)for x in C];S=[frozenset(A[i])for i in range(27)]+S
 # For core vertices, S is their known core-neighbour set. Every site has its core neighbours fixed.
 V=list(range(len(S)));L=L+labs;q=[set()for x in V]
 H=[set()for x in V]
 for i in V:
  for j in range(i):
   if i<27:ok=j in S[i]
   elif j<27:ok=j in S[i]
   else:
    t=S[i]&S[j];ok=len(t)<=1 and (not t or neg(L[i],L[j])==L[next(iter(t))])
    if ok:
     for x,y in [(i,j),(j,i)]:
      if any(2-int(h in S[x])-len(S[x]&S[h])==0 for h in S[y]):ok=False;break
   if ok:q[i].add(j);q[j].add(i)
 anchor=[]
 for i in V:
  if i<27:anchor.append(tuple(9*j+M[F[i//9][j]][i%9]for j in range(3)))
  else:anchor.append(C[i-27])
 tri=[];local=[[]for _ in V]
 for i in V:
  for j in q[i]:
   if j>=i:continue
   for k in q[i]&q[j]:
    if k>=j or neg(L[i],L[j])!=L[k]:continue
    tr=tuple(sorted((i,j,k)))
    if any(len(S[x]&S[y]-{z}) for x,y,z in ((i,j,k),(j,k,i),(k,i,j))):continue
    cl=0
    for g in range(3):
     a,b,c=(anchor[x][g]for x in tr)
     if len({a,b,c})==3 and L[i][g]==L[j][g]==L[k][g]:
      cl|=1<<g
    if cl.bit_count()>1:continue
    t=len(tri);tri.append((tr,cl))
    for x in tr:local[x].append(t)
 return A,R,C,L,S,q,tri,local
def prune(rep):
 A,R,C,L,S,q,tri,local=poss(rep);vset=set(range(len(L)));tset=set(range(len(tri)))
 for it in range(30):
  upd=set();kl=set()
  for i in sorted(vset):
   ds=local[i];cl=0;ns=set();neu={}
   for t in ds:
    if t not in tset:continue
    tr,color=tri[t];cl|=color;ns.update(tr)
   if cl!=7 or not S[i].issubset(ns) or len(ns)<=14:upd.add(i);continue
   # Exact vertex-wise second-neighbour capacities to 27 real core sites. Independent partner choices relaxation.
   needed=[(12*int(h==i)+2-int(h in S[i])-len(S[i]&S[h]))for h in range(27)]
   ext=ns-set(range(27))
   if any(sum(h in S[x]for x in ext)<w for h,w in enumerate(needed)):upd.add(i);continue
  if not upd:break
  if any(v<27 for v in upd):return None
  vset-=upd;tset-={t for x in upd for t in local[x]}
 return A,R,C,L,S,q,tri,local,vset,tset
