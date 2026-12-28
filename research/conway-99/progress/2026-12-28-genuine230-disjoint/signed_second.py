#!/usr/bin/env python3
from itertools import combinations
from collections import Counter
from functools import lru_cache
from pathlib import Path
import argparse,json
POP=[i.bit_count() for i in range(16)]
def gen_stars(j,nn,zz,U,allmix=False,centerzero=True):
 E=((0,1),(2,3))[:j]; pm=[sum(1<<next(v for v in e if v!=i) for e in E if i in e) for i in range(4)]
 s=POP[U];assert (zz if centerzero else nn)[U]
 if centerzero and any((U>>a)&(U>>b)&1 for a,b in E):return []
 budget=tuple(2-((U>>p)&1)-POP[U&pm[p]] for p in range(4))
 if min(budget)<0:return []
 tr=[];n=tuple(nn[i]-(not centerzero and i==U) for i in range(16));z=tuple(zz[i]-(centerzero and i==U) for i in range(16))
 # All selected positive-neighbour pairs of size >=2 on masks must be distinct.
 pairbits=[sum(1<<k for k,(a,b) in enumerate(combinations(range(4),2)) if (i>>a)&(i>>b)&1) for i in range(16)]
 choices=tuple(i for i in range(1,16) if POP[i&U]<=1)
 def dec(bud,i,k):return tuple(v-k*((i>>j)&1) for j,v in enumerate(bud))
 def subsets(pool,kt,cap,bud,seen,exact):
  ch=sorted((x for x in choices if pool[x]),key=lambda x:(-POP[x],x))
  def rec(pi,kt,bud,seen,acc):
   if kt<0 or min(bud)<0:return
   if pi==len(ch) or not any(bud) or kt==0:
    if not (exact and any(bud)) and kt<=pool[0]:yield tuple(sorted([0]*kt+acc)),bud,seen
    return
   m=ch[pi];r=min(kt,pool[m],*(v for j,v in enumerate(bud) if (m>>j)&1))
   if pairbits[m]:r=min(r,0 if seen&pairbits[m] else 1)
   for k in range(r+1):yield from rec(pi+1,kt-k,dec(bud,m,k),seen|(pairbits[m] if k else 0),acc+[m]*k)
  return rec(0,kt,bud,seen,[])
 def match(A,B):
  # U-positive neighbours have their unique partners fixed by masks.
  rem=tuple((i,1) for i in A if not i&U)+tuple((i,0) for i in B if not i&U)
  if len(rem)%2:return False
  @lru_cache(None)
  def f(data):
   if not data:return True
   (x,g),*r=data;prev=None
   for i,(y,h) in enumerate(r):
    if (y,h)==prev:continue
    prev=(y,h)
    if x&y or (g and h and (not centerzero or not x or not y)):continue
    if f(tuple(r[:i]+r[i+1:])):return True
   return False
  return f(tuple(sorted(rem,key=lambda e:(-e[1],POP[e[0]],e[0]))))
 for A,bud,seen in subsets(n,4+s if centerzero else s,0,budget,0,False):
  if not centerzero and 0 in A:continue
  found=False
  for B,_,_ in subsets(z,(10 if centerzero else 14)-2*s,0,bud,seen,True):
   if match(A,B):
    if allmix:tr.append((A,B))
    found=True
    if not allmix:break
  if found and not allmix:tr.append(A)
 return tr
def sparse_col(s,a):
    y=Counter(a);h=Counter({('tot',s):1})
    for t,v in y.items():
        if s!=t:h['sym',min(s,t),max(s,t)]=v if s<t else -v
        h['w',min(s,t),max(s,t)]+=v
        if v>=2:h['w',t,t]+=v*(v-1)
    for t,u in combinations(y,2):h['w',min(t,u),max(t,u)]+=2*y[t]*y[u]
    return h
def replay(data,prices):
    excluded=set();ct=0;minslack=None;closest=None
    for tag,cert in prices.items():
        j,i=map(int,tag.split('.'));n,z,_=data[str(j)][i];N={k+16*h:v for h,arr in enumerate((n,z)) for k,v in enumerate(arr) if v}
        if 'empty' in cert:
            k=cert['empty'];assert k in N and not gen_stars(j,n,z,k%16,True,k>=16)
            excluded.add(tag);continue
        price={tuple(row):v for row,v in cert['prices']}
        rhs=sum(price.get(('tot',k),0)*v for k,v in N.items())
        keys=sorted(N)
        for ix,s in enumerate(keys):
            for t in keys[ix:]:
                pairs=N[s]*N[t] if s!=t else N[s]*(N[s]-1)//2
                rhs+=price.get(('w',s,t),0)*2*(2-((s&t)&15).bit_count())*pairs
        assert rhs<0,(tag,rhs);closest=rhs if closest is None else max(rhs,closest)
        for s in keys:
            for a,b in gen_stars(j,n,z,s%16,True,s>=16):
                c=sparse_col(s,tuple(a)+tuple(x+16 for x in b))
                y=sum(price.get(r,0)*v for r,v in c.items());assert y>=0,(tag,s,a,b,y)
                ct+=1;minslack=y if minslack is None else min(y,minslack)
        excluded.add(tag)
    assert len(excluded)==23 and closest<0 and minslack>=0
    print('PASS 22 strict integer separators plus one empty-star row;',ct,'complete signed columns; minimum column',minslack,'least strict RHS',closest)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('population',type=Path);p.add_argument('prices',type=Path);args=p.parse_args()
    replay(json.loads(args.population.read_text()),json.loads(args.prices.read_text()))

