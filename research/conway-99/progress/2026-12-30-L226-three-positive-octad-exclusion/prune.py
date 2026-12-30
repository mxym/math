from pathlib import Path
from collections import Counter
import gzip,base64,json
import numpy as np
import profiles,geometry,labels,joined
here=Path(__file__).resolve().parent
def cert(A,b,h,g,y):
 A=A.astype(np.int64)
 b=np.asarray(b,dtype=np.int64);h=np.asarray(h,dtype=np.int64)
 v=np.zeros(len(b),dtype=np.int64)
 assert len(y)==len(set(i for i,j in y)) and all(isinstance(i,int)and 0<=i<len(v)and isinstance(j,int)and abs(j)<10**9 for i,j in y)
 for i,j in y:v[i]=j
 assert int(max(abs(v)))*(int(abs(A).sum())*int(max(h))+int(abs(b).sum()))<2**62
 assert int(h@np.minimum(0,A.T@v)-b@v)==g and g>0
def prune():
 pp={r[0]:r[1:] for r in [json.loads(v)for v in gzip.decompress(base64.b64decode(''.join(p.read_text()for p in sorted(here.glob('tariff.*.b64'))))).splitlines()]}
 S=Counter();live={2:[],3:[]};nw=0;gaps=[]
 for i,d in enumerate(profiles.enum()):
  t=d[0]
  if t not in live:continue
  reason=geometry.first(d)
  if reason!='open':assert i not in pp;S[t,reason]+=1;continue
  if i not in pp:live[t].append(i);S[t,'open']+=1;continue
  lev,g,y=pp.pop(i);assert lev in (0,1);A,b,h,*_=[labels.model,joined.work][lev](d)
  cert(A,b,h,g,y);S[t,lev]+=1;nw+=len(y);gaps.append(g)
 assert not pp
 assert [sum(n for (tt,k),n in S.items()if tt==t)for t in (2,3)]==[1056,490]
 assert [len(live[t])for t in (2,3)]==[102,78]
 print('strict low profiles',sorted(S.items(),key=str),'terms',nw,'minimum gap',min(gaps),flush=True)
 return live
if __name__=='__main__':prune()
