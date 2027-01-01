from itertools import combinations,permutations,product
from collections import Counter
from pathlib import Path
from functools import lru_cache
import sys,subprocess
top=Path(__file__).resolve().parent
from hosts import blocks,e
import os
from functools import lru_cache
def match(G,n,k):
 @lru_cache(None)
 def go(mask,r):
  if r<=0:return True
  if mask.bit_count()<2*r:return False
  i=(mask&-mask).bit_length()-1
  return go(mask^(1<<i),r) or any(go(mask^(1<<i)^(1<<j),r-1)for j in range(i+1,n)if mask>>j&1 and (i,j) in G)
 return go((1<<n)-1,k)
def hlist(ex,n,y):
 c=len(ex);T=range(min(n,c+2*y));forms=set()
 ps={k:list(permutations([i for i,x in enumerate(ex)if x==k]))for k in set(ex)}
 for h in combinations(combinations(T,2),y):
  ro=sorted(set(sum(h,()))-set(range(c)));key=None
  for PP in product(*(ps[k]for k in sorted(ps))):
   dd={v:j for k,p in zip(sorted(ps),PP)for v,j in zip((i for i,x in enumerate(ex)if x==k),p)}
   for rr in permutations(range(c,c+len(ro))):
    mp=dd|dict(zip(ro,rr))
    g=tuple(sorted(e(mp[a],mp[b])for a,b in h))
    if key is None or g<key:key=g
  forms.add(key)
 return forms
@lru_cache(None)
def small(n,dm,dM):
 if n<=1:return (set(),)
 dM=min(dM,n-1);dm=max(0,dm)
 lines=subprocess.check_output([os.environ['ORD_SMALL'],str(n),str(dM),str(dm)]).splitlines()
 pairs=[(i,j)for j in range(n)for i in range(j)]
 return [set(v for l,v in enumerate(pairs) if int(st)>>l&1) for st in lines]
def canon(n,H,G):
 mat=[[int(e(i,j)in H)+2*int(e(i,j)in G)for j in range(n)]for i in range(n)]
 def rec(P):
  while True:
   Q=[]
   for C in P:
    cells={}
    for i in C:
     key=tuple((sum(mat[i][j]==1 for j in cc),sum(mat[i][j]==2 for j in cc))for cc in P)
     cells.setdefault(key,[]).append(i)
    Q+= [cells[k]for k in sorted(cells)]
   if len(Q)==len(P):break
   P=Q
  if len(P)==n:
   seq=[b[0]for b in P];return tuple(mat[i][j]for l,i in enumerate(seq)for j in seq[:l])
  ix=min((len(x),k)for k,x in enumerate(P)if len(x)>1)[1]
  C=P[ix]; reps=[]
  for i in C:
   if not any(all(k in (i,j)or mat[i][k]==mat[j][k]for k in range(n))for j in reps):reps.append(i)
  return min(rec(P[:ix]+[[i],[j for j in C if j!=i]]+P[ix+1:])for i in reps)
 return rec([list(range(n))])
def diagrams(ex,ones,n,outfile,limit=0):
 degrees=list(ex)+[4]*(n-len(ex));s=Counter();mem=set()
 hforms=hlist(ex,n,ones)
 for hp in sorted(hforms):
  a=max([len(ex)]+[v+1 for e0 in hp for v in e0]);r=n-a
  if any(sum(i in ed for ed in hp)>degrees[i]for i in range(a)):continue
  gd=[n-1-2*degrees[i]+sum(i in ed for ed in hp)for i in range(n)]
  if min(gd)<0 or max(gd)>=n:continue
  H=set(hp)
  @lru_cache(None)
  def inside(rem):
   if not any(rem):return ((),)
   i=max(range(a),key=rem.__getitem__)
   pot=[j for j in range(a)if i!=j and rem[j] and e(i,j)not in H]
   if len(pot)<rem[i]:return ()
   ans=[]
   for v in combinations(pot,rem[i]):
    sub=tuple(0 if k==i else rem[k]-int(k in v)for k in range(a))
    edges=tuple(e(i,j)for j in v)
    ans.extend(edges+rest for rest in inside(sub))
   return ans
  for base in small(r,max(0,n-9-a),n-9):
   dem=[n-9-sum(i in f for f in base)for i in range(r)]
   B={e(i+a,j+a) for i,j in base}
   if min(dem,default=0)<0 or max(dem,default=0)>a:continue
   old=[next((j for j in reversed(range(i))if all(k in (i,j)or ((e(i,k)in base)==(e(j,k)in base))for k in range(r))),-1)for i in range(r)]
   def rec(i,need,attachments):
    if any(u>(a-1)+(r-i)for u in need):return
    if i==r:
     for g in inside(tuple(need)):
      G=B|set(g)|{(v,a+j)for j,vs in enumerate(attachments)for v in vs}
      if not match(G,n,n-6):continue
      key=canon(n,H,G)
      if key in mem:continue
      mem.add(key);s['hosts']+=1
      for row in blocks(H,G,n):
       s['designs']+=1;print(*(sum(1<<i for i in b)for b in row),file=outfile)
     return
    lo=attachments[old[i]]if old[i]>=0 else ()
    for vs in combinations([v for v in range(a)if need[v]],dem[i]):
     if vs<lo:continue
     rec(i+1,[u-int(j in vs)for j,u in enumerate(need)],attachments+[vs])
   rec(0,list(gd[:a]),[])
 return s

