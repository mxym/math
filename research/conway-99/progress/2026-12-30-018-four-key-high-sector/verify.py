from itertools import combinations_with_replacement as cr,combinations as co,product
from math import comb
from collections import defaultdict,Counter
from functools import lru_cache
from pathlib import Path
import json
B=json.loads(Path(__file__).resolve().with_name('cores.json').read_text())
@lru_cache(None)
def options(m,d):
 if m>2:
  return [v for v in range(1<<m)if all(d-1<=sum(v>>i&1 for i in a)<=d for a in co(range(m),3))]
 return [v for v in range(1<<m) if d-2<=(v.bit_count())<=d]
# tuple index P4:2,I5:2,e6/e7/e8/e9 4:3. All rates MUST count a registration of I at each of its five keys
def ledger():
 out=set();gr=Counter()
 for m in [2,3,4]:
  for c4,c3 in [(0,v)for v in range(5)]+[(1,0)]:
   c2=12-6*c4-3*c3;d=(2,)*c2+(3,)*c3+(4,)*c4
   for q in product(*(cr(options(m,i),n) for i,n in ((2,c2),(3,c3),(4,c4)))):
    v=sum(q,());uu=[[k for k,t in enumerate(v) if t>>i&1] for i in range(m)]
    bs=[sum(d[j]-1 for j in u)-7 for u in uu]
    if min(bs)<0 or max(bs)>(1 if m==2 else 0) or sum(bs)>1:continue
    if any(sum(d[j]for j in u)>16 or len(u)+b>9 for u,b in zip(uu,bs)):continue
    classes=[(b,sum(d[j]==3 for j in u),sum(d[j]==4 for j in u),c3-sum(d[j]==3 for j in u))for u,b in zip(uu,bs)]
    if any(z[3]>1 or z[2]!=c4 for z in classes):continue
    edges=[];ok=True
    for i,j in co(range(m),2):
     ij=set(uu[i])&set(uu[j]);r=len(ij);E=sum(d[k]for k in ij)
     if r==3 and 6<=E<=9:op=[E-4]
     elif m==2 and r==2 and not any(bs):
      op=[0]+([1] if all(not b for b in bs)else [])+([E+1-4]if 6<=E+1<=9 else [])
     else:ok=False;break
     edges.append(((i,j),op))
    if not ok:continue
    for tt in product(*(o for z,o in edges)):
     h=[[0]*6 for i in range(m)]
     for ((i,j),o),c in zip(edges,tt):
      h[i][c]+=1;h[j][c]+=1
     out.add((tuple(classes),tuple(tt)))
     gr[m]+=1

 return out,gr
def rows():
 out=[]
 for a in B:
  at=[sum(((r>>i)&1)<<j for j,r in enumerate(a))for i in range(9)]
  ss=Counter()
  for rs in [a,at]:
   for u in co(range(9),4):
    t=sum(1<<i for i in u);g=[(t&r).bit_count()for r in rs]
    ss[g.count(0),g.count(3),g.count(4)]+=1
  out.append(ss)
 return out


# Twice the local endpoint charge, in basis order C below, plus an integral
# penalty for each joined-graph nonedge. Rows are verified literally, no LP needed.
C=[(0,0,0),(0,0,1),(0,1,0),(0,2,0),(0,3,0),(1,0,0),(1,1,0),(1,2,0),(1,3,0)]
prices=[
((2,2,1,1,1,1),[2,2,2,3,3,0,0,0,0],207),
((3,3,1,1,1,1),[3,2,3,3,3,0,0,0,0],242),
((0,0,1,0,0,0),[2,0,1,0,0,0,0,0,0],56),
((0,0,0,1,0,0),[0,0,2,1,0,0,0,0,0],108),
((0,0,0,0,1,0),[0,2,0,3,1,0,0,0,0],153),
((0,0,0,0,0,1),[0,0,0,0,2,0,0,0,0],12),
((1,1,1,1,0,0),[2,0,2,1,0,0,0,0,0],122),
((3,3,1,1,1,0),[3,2,3,3,1,0,0,0,0],234),
((2,2,2,2,1,1),[4,2,4,3,3,0,0,0,0],288)]
if __name__=='__main__':
 import hashlib
 tb,ct=ledger();core=rows()
 assert ct=={2:27,3:14,4:5}
 assert all(sum(r.values())==252 for r in core)
 for w,price,U in prices:
  K=0
  for classes,edges in tb:
   p=[price[C.index(c[:3])]for c in classes];m=len(p)
   assert 2*sum(w[j]for j in edges)<=sum(p)
   d=[0]*m
   for (i,j),e in zip(co(range(m),2),edges):d[i]+=w[e];d[j]+=w[e]
   K=max(K,*d,*(2*v-c for v,c in zip(d,p)))
  assert max(sum(r.get(k,0)*c for k,c in zip(C,price))for r in core)==2*U
  print('weights',w,'base',U,'general nonedge refund',K)
 print('PASS',ct,'full high-site multisets with edge types; nine tariffs on all 26 two-shore cores.')
