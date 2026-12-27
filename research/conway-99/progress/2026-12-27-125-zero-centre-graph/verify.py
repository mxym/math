#!/usr/bin/env python3
"""Necessary physical two-centre shapes. Standard library, pure integer."""
from itertools import combinations
from functools import lru_cache
def norm(m,r,e,a): return 82-9*m+2*m*m-14*(a+r+e)
def viable(q,v):
 if v<11*abs(q):return False
 if q==0 and 0<v<14:return False
 if abs(q)==1 and v<21:return False
 if abs(q)==2 and v==30:return False
 return True
def partitions(n,least=1):
 if not n:yield ()
 for k in range(least,min(n,5)+1):
  for p in partitions(n-k,k):yield (k,)+p
@lru_cache(None)
def maximum_edges(shape):
 res=[0];tot=0
 for k in shape:
  m=abs(k); ar=[0]+[i-1 for i in range(1,m+1)]
  if k<0:ar[m]+=1
  nr=[-100]*(tot+m+1)
  for a,x in enumerate(res):
   for b,y in enumerate(ar):nr[a+b]=max(nr[a+b],x+y)
  res=nr;tot+=m
 return tuple(res)
def exact_edges(shape):
 sets=[{0}]
 for k in shape:
  m=abs(k);ee=[(j,j+1)for j in range(m-1)]
  if k<0:ee.append((m-1,0))
  rr=[set()for i in range(m+1)]
  for mask in range(1<<m):
   z=sum(((mask>>u)&(mask>>v)&1) for u,v in ee);rr[mask.bit_count()].add(z)
  out=[set()for i in range(len(sets)+m)]
  for i,g in enumerate(sets):
   for j,h in enumerate(rr):
    out[i+j].update(x+y for x in g for y in h)
  sets=out
 return sets
def run():
 outs=[]
 for a in range(3):
  for h in range(min(2,1+a,(3+a)//2)+1):
   for l in range((12-5*a-h)//3+1):
    b=12-5*a-h-3*l
    if l>=2 and a>=1:continue
    if a==2 and l:continue
    cand=[]
    for cs in range(b//4+1):
     for p in partitions(b-4*cs):
      if a>=1 and (cs or (p and p[-1]>=5)):continue
      if a==2 and any(u>1 for u in p):continue
      shape=(-4,)*cs+p
      e=exact_edges(shape);assert tuple(map(max,e))==maximum_edges(shape)
      if all(viable(4-v-r,norm(v+r,r,t,a))for v,S in enumerate(e)for r in range(l+1)for t in S):
       cand.append((max(e[-1]),shape))
    if cand:outs.append((a,h,l,b,max(x for x,s in cand),len(cand)))
    else:outs.append((a,h,l,b,None,0))
 return outs
if __name__=='__main__':
 expected=[[0,0,0,12,9,48],[0,0,1,9,6,18],[0,0,2,6,4,7],[0,0,3,3,1,2],[0,0,4,0,0,1],[0,1,0,11,8,38],[0,1,1,8,6,15],[0,1,2,5,3,5],[0,1,3,2,1,2],[1,0,0,7,4,8],[1,0,1,4,2,4],[1,1,0,6,3,7],[1,1,1,3,2,3],[1,2,0,5,3,6],[1,2,1,2,1,2],[2,0,0,2,0,1],[2,1,0,1,0,1],[2,2,0,0,0,1]]
 rows=run();assert [list(x) for x in rows]==expected
 for row in rows:print(*row)
 print('PASS: 18 unrestricted no-230 source strata; necessary profiles only.')
