"""Rebuild the complete three-prism incidence obstruction.  NumPy for integer products only."""
from pathlib import Path
from collections import Counter
from hashlib import sha256
import json,gzip,base64
import numpy as np
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import rim,union,grid,charts,last
here=Path(__file__).resolve().parent
raw=gzip.decompress(base64.b64decode(''.join(p.read_text().strip()for p in sorted(here.glob('prices-*.b64')))))
assert sha256(raw).hexdigest()=="c2472fc4587572d921498cd2385a49a81a7e7bb22e757412713cfcd7a5868a1e"
records=json.loads(raw);assert len(records)==3
seen=[set() for _ in records];cnt=Counter();hist=Counter();marg=[]
def exact(phase,key,t):
 rec=records[phase].get(key)
 if rec is None:return False
 assert key not in seen[phase];seen[phase].add(key)
 kind=rec['kind'];cnt[phase,kind]+=1
 if t is None:assert kind=='core';return True
 M,b=t;assert kind=='cert' and M.shape[1]==rec['cols']
 v=[0]*len(b)
 for k,z in rec['v']:
  assert type(k)==int and 0<=k<len(v) and type(z)==int and z!=0 and not v[k];v[k]=z
 assert sum(map(abs,v))*max(int(np.abs(M).max()),int(np.abs(b).max()))<2**62
 val=np.array(v,dtype=np.int64)
 assert int((val@M).min())>=0 and -int(val@b)==rec['rhs']>0
 marg.append(rec['rhs']);hist[phase]+=M.shape[1]
 return True
survive=[];levels=[]
for i in range(7):
 gross,boards=rim.kernel(i);levels.append((gross['all'],len(boards)))
 for j,B in enumerate(boards):
  if exact(0,f'{i}-{j}',grid.mat(i,B)):continue
  for ss in union.subchoices(i,B):
   if not exact(1,f'{i}-{j}-{ss}',union.mat(i,B,ss)):survive.append((i,j,ss,B))
assert levels==[(32,32),(16,16),(15,14),(36,35),(14,14),(14,14),(24,24)]
assert [(i,j,ss) for i,j,ss,B in survive]==[(1,0,0)]
print('Complete cap layers:',levels,'only residual (type,cap,old-members)=(1,0,0)',flush=True)
i,j,ss,B=survive[0];p,G,E,L=B;uu=union.mat(i,B,ss,labels=True)
ee=sum(1<<h for h,m in enumerate(G[:18]) if (p&m).bit_count()==1 and not(p>>h&1))
data=(p,G,E,L,uu,ee);P=charts.enum(data)
assert len(P)==396
for j,x in enumerate(P):
 assert exact(2,f'{j}-None',last.mat(data,x))
assert all(set(rr)==s for rr,s in zip(records,seen))
print('All second-prism charts:',len(P),'open: 0')
print('Core and integer certificates',sorted(cnt.items()),'columns',sorted(hist.items()),'minimum positive margin',min(marg),'proof-data SHA256',sha256(raw).hexdigest())

