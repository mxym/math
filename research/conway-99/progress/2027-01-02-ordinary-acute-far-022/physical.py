from front import *

import json,sys,time
from pathlib import Path
from itertools import chain
D0=[43,86,89,101,149,172,178,202]
D=[x<<8 for x in D0]+[mask(i for i,y in enumerate(D0)if y>>j&1)for j in range(8)]
def bits(v):return tuple(i for i in range(v.bit_length())if v>>i&1)
@cache
def inner():
 E={}
 for p in range(8):
  for q in range(8,16):
   if D[p]>>q&1:continue
   P=[i for i in range(8)if i!=p and not(D[q]>>i&1)];Q=[i for i in range(8,16)if i!=q and not(D[p]>>i&1)]
   for A,B in product(permutations(P),permutations(Q)):
    o=(p,)+A+(q,)+B;used=mask(o);trace=lambda m:mask(i for i,v in enumerate(o)if m>>v&1)
    H=tuple(trace(D[v])for v in o);co=tuple(npc(D[v]&D[w]&~used)for v,w in C(o,2))
    mats=tuple(sorted(((-1 if j>=8 else 1),trace(D[j]))for j in range(16)if not(used>>j&1)))
    E.setdefault(H,set()).add((co,mats))
 return E
def phys(board,h,kind):
 H=shore(0,7);J=shore(*( (0,7) if kind==0 else (1,6)))
 return (h//2,*(14+i for i,L in enumerate(J)if h in L),3+h//2,*(6+i for i,L in enumerate(H)if h in L))
def opts(N,o):
 used=mask(o);trace=lambda m:mask(i for i,v in enumerate(o)if m>>v&1)
 H=tuple(trace(N[v])for v in o)
 cb=tuple(2-(N[v]>>w&1)-npc(N[v]&N[w]&~used)for v,w in C(o,2))
 return sorted({l for co,l in inner().get(H,())if all(i<=j for i,j in zip(co,cb))})
def build(N,kind,choice=()):
 P=tuple(range(3))+tuple(range(6,14));Q=tuple(range(3,6))+tuple(range(14,22));pos=mask(P)
 os=[phys(N,i,kind)for i in range(6)];optsl=[opts(N,o)for o in os];assert all(optsl),(os,kind)
 optsl=[[ls[dict(choice)[i]]] if i in dict(choice) else ls for i,ls in enumerate(optsl)]
 pool=[set(y for l in ls for y in l)for ls in optsl]
 cb=[2-(N[v]>>w&1)-npc(N[v]&N[w])for v,w in C(range(22),2)];aa=[0]*22
 for (v,w),n in zip(C(range(22),2),cb):
  if n:aa[v]|=1<<w;aa[w]|=1<<v
 f=[(mask(o[:4]),mask(o[4:]))for o in os]
 rows=[]
 def add(m,c):
  if npc(m&pos)*2!=npc(m):return
  if any(npc(N[j]&m)>2-(m>>j&1)for j in range(22)):return
  jj=[i for i in range(3)if ((m>>i)^(m>>(3+i)))&1]
  if len(jj)>1:return
  opts=[(h,int(m>>(3+h//2)&1)*2-1)for h in (2*jj[0],2*jj[0]+1)]if jj else [(-1,0)]
  for j,s in opts:
   if j>=0:
    t=mask(k for k,v in enumerate(os[j])if m>>v&1)
    if (s,t)not in pool[j]:continue
   if any(k!=j and max(npc(u&m),npc(v&m))>2 for k,(u,v)in enumerate(f)):continue
   rows.append((m,j,s))
 def dfs(m,keep):
  add(m,keep)
  while keep:
   c=keep&-keep;keep-=c;j=c.bit_length()-1
   mm=m|c
   if any(npc(N[z]&mm)>2-(mm>>z&1)for z in bits(mm)):continue
   if npc(mm&pos)>7 or npc(mm&~pos)>7:continue
   dfs(mm,keep&aa[j])
 dfs(0,(1<<22)-1)
 return os,f,optsl,cb,rows

@cache
def autos(k):
 A=[shore(0,7),shore(*((0,7)if k==0 else(1,6)))]
 out=[]
 for p in permutations(range(3)):
  for g in range(8):
   rel=tuple(2*p[i//2]+((i&1)^(g>>(i//2)&1))for i in range(6))
   vv=[[tuple(sorted(rel[v]for v in x))for x in s]for s in A]
   for flip in range(2):
    B=[{tuple(sorted(s)):i for i,s in enumerate(t)}for t in A]
    if not all(all(v in B[l^flip]for v in vv[l])for l in range(2)):continue
    perm=tuple(3*(s^flip)+p[j]for s in range(2)for j in range(3))+tuple(6+8*(l^flip)+B[l^flip][v] for l in range(2)for v in vv[l])
    assert len(set(perm))==22;out.append(perm)
 return out
def canon(k,N):
 def permute(u):
  V=[0]*22
  for i,n in enumerate(N):
   for j in range(22):
    if n>>j&1:V[u[i]]|=1<<u[j]
  return tuple(V)
 return min(map(permute,autos(k)))
