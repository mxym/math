"""Exact replay. Set OPENBLAS_NUM_THREADS=1. NumPy/SciPy sparse integer arithmetic only; no optimizer."""
from pathlib import Path
import os,sys,base64,gzip,hashlib,json
from collections import Counter
from itertools import combinations,product
import numpy as np
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
import boards as H, rows as E, roles as R
raw=base64.b64decode(''.join(p.read_text().strip()for p in sorted(here.glob('proof*.txt'))),validate=True)
assert hashlib.sha256(raw).hexdigest()==(here/'gzsha').read_text().strip()
ps=json.loads(gzip.decompress(raw));actual=list(H.rec([],list(range(64))))
assert len(actual)==len(ps)==778
def price(A,b,y,ne):
 # First bound the signed sums and all products, then evaluate on the generated integer columns.
 assert A.ndim==2 and len(y)==len(b)==len(A) and all(isinstance(y0,int)for y0 in y)
 assert all(y0>=0 for y0 in y[ne:])
 bound=(max(np.abs(A).max(initial=0),np.abs(b).max(initial=0)).item()+1)*sum(map(abs,y))
 assert bound<2**62
 a=np.array(y,dtype=np.int64)
 assert (a@A).min()>=0 and int(a@b)<0
C=Counter();fours=[];live=[];hist=Counter()
for j,((L,g),proof)in enumerate(zip(actual,ps)):
 tag=proof[0];C[tag]+=1
 full=all(L[k].bit_count()==2 for k in (3,4,7,8))
 if full:fours.append(j)
 S=E.state(g);assert S is not None;b,A,((ind,co,ms),(Y,Z,ad))=S
 if tag=='local':assert np.any((A.min(axis=1)>=0)&(b<0))or np.any((A.max(axis=1)<=0)&(b>0));continue
 if tag=='base':price(A,b,proof[1],len(b));continue
 ss=E.start(g);m=ss[1];Di={r:[v for v in m if v&63==r]for r in R.V};v=ss[0],ss[2],Di,ss[3],E.C
 if tag=='price':
  x=E.span(ss);assert x is not None and len(x)==4;m,b,A,ne=x;price(A,b,proof[1],ne);continue
 if tag=='role':
  status,n=R.verify30(v);assert status is False and n==proof[1];continue
 assert tag=='left'
 i,ms,zz,hi,lo=E.prop(S);miss=[]
 for t in range(5):
  p=np.flatnonzero(Z[:,t]==1)
  fee=sum(not any(ad[x,h] and ad[y,h] and Z[h,t]==0 for h in range(18)) and not any((a>>int(x)&1)and (a>>int(y)&1)for a in ms[zz[:,t]==0].tolist())for x,y in combinations(p,2));miss.append(fee)
 assert proof[1]==miss
 h=sum(bool(t)for t in miss);hist[h]+=1
 if full:live.append((j,L))
 else:assert h>=2
print('named weighted orbit representatives',len(actual),'stages',dict(C),'forced distinct high receipts histogram',dict(sorted(hist.items())))
print('four contiguous prism rung blocks',len(fours),'five retained:',live)
assert len(fours)==31 and len(live)==5 and [j for j,L in live]==[390,391,394,395,396]
for j,L in live:
 assert L[0]==1 and L[2]==4 and all(x.bit_count()==2 for x in L[3:])
assert C['left']==313 and hist[0]==5 and not hist[1]
print('PASS all 778 cases, no optimization or budgeted pruning; the 313 retained labels are not graph constructions.')

