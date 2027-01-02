from pathlib import Path
import sys,json,itertools,hashlib
from collections import Counter
from itertools import combinations
from functools import lru_cache
D=Path(__file__).resolve().parent
def setup(d):
 shapes=[[int(x) for x in l.split()] for l in (D/'input.txt').read_text().splitlines()]
 lines=(D/'mats.txt').read_text().splitlines()
 idx,g=lines[d].split();S=shapes[int(idx)];it=iter(map(int,g));G=[[0]*12 for i in range(12)]
 for i in range(12):
  G[i][i]=16
  for j in range(i):G[i][j]=G[j][i]=next(it)
 return S,G
keys=list(combinations(range(12),2))+[(i,12)for i in range(12)]
def model(d):
 S,G=setup(d); H=[[bool(s>>j&1)for s in S]for j in range(12)]
 cnt=[[sum(H[u][i]for u in e if u<12)for i in range(12)]for e in keys];R={};U=set()
 def row(k,b,upper=False):
  R[k]=2*b
  if upper:U.add(k)
 for k in range(78):row(('key',k),1)
 for j in range(12):row(('mate',j),1)
 for u in range(12):
  for v in range(u,12):row(('cross',u,v),1 if u==v else 4)
 for i in range(12):
  row(('occ',i),4);row(('db',i),2);row(('blind',i),-11,1);row(('hi',i),8,1);row(('cap',i),1,1)
  for u in range(12):
   row(('eval',i,u),3*H[u][i]-1)
   if not H[u][i]:row(('pos',i,u),1,1)
  for j in range(i):
   if G[i][j]<2:row(('op',i,j),2-G[i][j])
 def cols():
  for k,(u,v)in enumerate(keys):
   if v<12 and max(cnt[k])<=1:
    q=Counter({('key',k):2,('mate',u):2,('mate',v):2,('cross',u,v):8})
    for a,b in [(u,v),(v,u)]:
     for j in range(12):
      if H[b][j]:q['eval',j,a]-=2
    yield ('M',u,v),q
   for l in range(k,78):
    if (v==12)!=(12 in keys[l]):continue
    for i in [-1]+[h for h in range(12)if cnt[k][h] and not cnt[l][h]]:
     for j in [-1]+[h for h in range(12)if cnt[l][h] and not cnt[k][h]]:
      if (k==l and i>j)or(min(i,j)>=0 and G[i][j]>=2):continue
      q=Counter()
      for a,b,f,g in [(k,l,i,j),(l,k,j,i)]:
       q['key',a]+=1
       for x in keys[a]:
        for y in keys[b]:
         if max(x,y)<12:q['cross',min(x,y),max(x,y)]+=1
       if f>=0:
        q['occ',f]+=1
        if cnt[a][f]==2:q['db',f]+=1
        if 12 in keys[a]:q['cap',f]+=1;q['hi',f]+=1
        for x in keys[a]:
         if x>=12:continue
         q['eval',f,x]+=1
         if not H[x][f]:q['pos',f,x]+=1;q['hi',f]+=2
       if g>=0:
        for x in keys[a]:
         if x<12:q['eval',g,x]-=1
       if min(f,g)>=0:q['op',max(f,g),min(f,g)]+=1
       for h in range(12):
        if h in (f,g):continue
        if max(cnt[a][h],cnt[b][h])==2:q['hi',h]+=1
        if cnt[a][h]==cnt[b][h]==0:q['blind',h]-=1
      yield ('R',k,l,i,j),q
 return R,U,cols
def verify(i,path=None):
 R,U,cs=model(i)
 weights=json.loads((path or D/f'price{i}.json').read_text())
 p={tuple(k):v for k,v in weights}
 assert len(p)==len(weights) and all(type(v) is int for v in p.values())
 assert p.keys()<=R.keys() and all(p.get(k,0)>=0 for k in U)
 tot=sum(v*R[k]for k,v in p.items());assert tot<0
 n=0;lo=10**18
 for _,c in cs():
  v=sum(p.get(k,0)*a for k,a in c.items());assert v>=0;lo=min(lo,v);n+=1
 assert (n,lo,tot)=={5:(22803,0,-108),28:(21903,0,-8)}[i]
 print('PASS',i,n,lo,tot,flush=True)
