from itertools import product
from functools import lru_cache
R={0:(0,2,2,10,0,0,0,0),1:(2,0,2,0,4,6,0,0),2:(1,1,0,1,0,1,0,10),4:(0,1,0,2,1,2,0,8),6:(0,0,0,4,0,4,0,6)}
def build(K,a,ell=8):
 pop=(2,2,4,20,8,12,10,41); bm=(0,2,a,16-a,ell-a,8-ell,K-ell,9+a-K+ell)
 ts=[(g,mark,(bm[g]if mark else pop[g]-bm[g])) for g in range(8)for mark in (0,1)if(bm[g]if mark else pop[g]-bm[g])]
 return ts
def nb(ts,i):
 g,mark,nn=ts[i]
 p=int(g in (2,3));h=int(g in (2,4,5))
 if g in R:rs=[R[g]]
 else:
  rs=[]
  for d in (range(3)if g==3 else range(1,4)if g==5 else range(1,5)):
   for m in range(5):
    vv=[p,h,m,4-p-2*h-m,d-m,4-h-2*p-d,4+h-p-d];vv.append(14-sum(vv))
    if min(vv)>=0:rs.append(vv)
 for row in rs:
  opts=[]
  for k,n in enumerate(row):
   sz=dict((s,q-(ii==i))for ii,(gg,s,q)in enumerate(ts)if gg==k)
   opts.append(range(max(0,n-sz.get(0,0)),min(n,sz.get(1,0))+1))
  for mm in product(*opts):
   if sum(mm)!=6+row[0]+4*(int(g==0)-mark):continue
   yield [mm[gg]if s else row[gg]-mm[gg] for gg,s,q in ts]
def local(ts):return [i for i in range(len(ts))if next(nb(ts,i),None)is None]
from pathlib import Path
import json
from collections import Counter
from math import comb
def prior():
 # the all-rank nine physical profiles, encoded by four exceptional populations
 S=[(0,0,0,3),(0,0,1,2),(1,0,0,2),(1,0,1,1),(1,1,1,0),(2,0,0,1),(2,0,1,0),(2,1,0,0),(3,0,0,0)]
 for aa,b,d1,d4 in S:
  # area A: total 20, sum20; Z: total12,sum20,no zeros; D0: total41,sum104,no zeros.
  z2=8-2*b;z1=12-z2-b
  d3=104-82+d1-2*d4;d2=41-d1-d3-d4
  yield ((aa,20-2*aa,aa),(0,z1,z2,b),(0,d1,d2,d3,d4))
@lru_cache(None)
def subset(hist,k):
 if not 0<=k<=sum(hist):return set()
 s=[{0}]+[set()for _ in range(k)]
 for d,n in enumerate(hist):
  for _ in range(n):
   for j in range(k,0,-1):s[j].update(x+d for x in s[j-1])
 return s[k]
def passes(k,l,a):
 if not(0<=l-a<=8 and 0<=k-l<=10):return False
 for aa,z,d in prior():
  m=[subset(aa,16-a),subset(z,8-l),subset(d,9+a-k+l)]
  if any(64-4*l-l+a-x-y in m[2]for x in m[0]for y in m[1]):return True
 return False
def check(K,l,a,v):
 ts=build(K,a,l);pops=[n for _,_,n in ts];n=len(ts)
 if 'missing'in v:
  assert next(nb(ts,v['missing']),None) is None;return
 walls=dict(v['y']);rhs={i:x for i,x in enumerate(pops)};terms=[];pos=n
 for i in range(n):
  for j in range(i,n):
   if i!=j:
    wt=walls.get(pos,0)
    if wt:terms.append((0,i,j,wt))
    pos+=1
   wt=walls.get(pos,0)
   if wt:terms.append((1,i,j,wt))
   rhs[pos]=2*pops[i]*pops[j]+12*int(i==j)*pops[i];pos+=1
 target=sum(k*rhs.get(j,0)for j,k in walls.items());cap=0;nr=0
 for r in range(n):
  mx=None
  for x in nb(ts,r):
   nr+=1;h=walls.get(r,0)
   for kind,i,j,w in terms:
    if kind==0:h+=w*((r==i)*x[j]-(r==j)*x[i])
    else:h+=w*(x[i]*x[j]+(r==i)*x[j])
   mx=h if mx is None or h>mx else mx
  assert mx is not None;cap+=mx*pops[r]
 assert nr==v['rows'] and target-cap==v['margin']>0
if __name__=='__main__':
 assert __debug__
 prices=json.loads(Path(__file__).with_name('prices.json').read_text());seen=set();keep=[];n0=0
 for k in range(1,17):
  for l in range(1,9):
   for a in range(5):
    if not passes(k,l,a):continue
    n0+=1;key=f'{k}-{l}-{a}'
    if key not in prices:keep.append((k,l,a));continue
    seen.add(key);check(k,l,a,prices[key])
 assert n0==158 and len(keep)==107 and seen==set(prices) and len(seen)==51
 assert sum('margin'in x for x in prices.values())==42
 hi=[max(k for k,l,c in keep if a==c)for a in range(5)]
 assert hi==[5,7,11,14,16]
 assert [(k,l,a)for k,l,a in keep if k>=15]==[(15,8,4),(16,8,4)]
 print('PASS 158 -> 107 necessary square-marked (K,leaf,cap) triples; 42 strict integer prices + 9 empty rooted types.')
 print('Maximum surviving K for 0..4 marked caps:',hi)
 print('A tight Q6 extension forces genuine 127; K16 forces genuine 125. Four-cap survivors not globally excluded.')
