import itertools as it, functools, json
from collections import Counter
from pathlib import Path
@functools.cache
def cols(k):return tuple(i for i in range(64) if i.bit_count()==k)
hp=(8,0,0,1,0,0)
def canon():
 S=set();nb=0
 perm=[p[:3]+p[3:]for a in [(0,1,2),(0,2,1)] for b in [(3,4,5),(3,5,4)] for p in (a+b,b+a)]
 lut=[[sum(1<<p[j] for j in range(6) if i>>j&1) for i in range(64)] for p in perm]
 def edgepairs(m):return tuple(sorted((tuple(sorted(m[:2])),tuple(sorted(m[2:])))))
 def add(sp,es):
  nonlocal nb
  key= (min(edgepairs([f[x] for x in sp]) for f in lut) if len(sp)==4 else min((f[sp[0]],tuple(sorted((f[sp[1]],f[sp[2]]))))for f in lut))
  if key in S:return
  S.add(key);nb+=1
  if any((sp[i]&sp[j]).bit_count() + sum(((min(i,k),max(i,k))in es and (min(j,k),max(j,k))in es) for k in range(len(sp)))>2-int((i,j)in es) for j in range(len(sp)) for i in range(j)):return
  if any((sp[i]&hp[j]).bit_count()+sum((min(i,k),max(i,k))in es and (sp[k]>>j&1)for k in range(len(sp))) >2-(sp[i]>>j&1) for i in range(len(sp))for j in range(6)):return
  ms=list(sp)
  for i in range(3):
   for j in range(3,6):
    t=(1<<i)|(1<<j);s=2-int(i==0 and j==3)-sum((v&t)==t for v in sp)
    if s<0:return
    ms +=[t]*s
  for beg in [0,3]:
   u=[6+(i==beg)-sum(m>>i&1 for m in ms) for i in range(beg,beg+3)]
   for a,b,c in [(0,1,2),(0,2,1),(1,2,0)]:
    v=u[a]+u[b]-u[c]
    if v<0 or v%2:return
    ms +=[((1<<(a+beg))|(1<<(b+beg)))]*(v//2)
  if len(ms)!=17:return
  # full core codegrees
  ne=[hp[i]|sum(1<<(j+6)for j,x in enumerate(ms)if x>>i&1)for i in range(6)]+[x|sum(1<<(j+6)for j in range(len(ms))if(min(i,j),max(i,j))in es)for i,x in enumerate(ms)]
  if any((ne[i]&ne[j]).bit_count()>2-(ne[i]>>j&1)for j in range(23)for i in range(j)):return
  return tuple(ms),tuple(sorted(es))
 pairs=[(i,j)for i,j in it.combinations_with_replacement(cols(3),2)if(i&j).bit_count()<=1]
 for pp,qq in it.combinations_with_replacement(pairs,2):
  v=add(pp+qq,{(0,1),(2,3)})
  if v:yield v
 for a in cols(4):
  for i,j in it.combinations_with_replacement(cols(3),2):
   if any((a&v).bit_count()>1 for v in (i,j))or(i&j).bit_count()>1:continue
   v=add((a,i,j),{(0,1),(0,2)})
   if v:yield v
 assert nb==702; print('canonical total',nb,flush=True)
