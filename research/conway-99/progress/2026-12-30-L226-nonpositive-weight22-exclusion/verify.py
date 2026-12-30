"""Strict integer replay. No optimization, floating-point comparisons or precomputed class populations."""
import base64,gzip,itertools,json
from collections import Counter
from pathlib import Path
import numpy as np
from scipy.sparse import vstack
import profiles, histograms as H,model
HERE=Path(__file__).resolve().parent
def archive(k):
 files=sorted(HERE.glob(k+'.*.b64'));assert files
 return [json.loads(l)for l in gzip.decompress(base64.b64decode(''.join(f.read_text()for f in files))).splitlines()]
def exact(R,t,q,ub,d,ys):
 R=R.astype(np.int64);t=np.asarray(t,dtype=np.int64);ub=np.asarray(ub,dtype=np.int64)
 y=np.zeros(len(t),dtype=np.int64)
 assert len(ys)==len(set(int(i)for i,z in ys))
 for i,z in ys:assert 0<=i<len(t) and int(z)==z and abs(z)<10**9;y[i]=z
 assert all(y[q:]>=0) and R.shape==(len(y),len(ub)) and np.all(ub>=0)
 # conservative signed-integer bound, computed in Python integers, covers matvec, min and both scalar sums.
 hi=max(abs(int(v))for v in y);L1=int(abs(R).sum());cap=int(ub.max(initial=0));assert hi*(L1*cap+int(abs(t).sum()))<2**62
 return int(ub@np.minimum(0,R.T@y)-t@y)==d and d>0
def root():
 T={(g,tuple(z)):(d,rs) for g,z,d,rs in archive('root')}
 survivors=[];nn=0;cc=0
 for g,z in profiles.cases():
  key=(g,tuple(z));nn+=1
  if key not in T:survivors.append(key);continue
  R,t,q,U=profiles.lp(g,z);d,rs=T.pop(key);assert exact(R,t,q,U,d,rs);cc+=len(rs)
 assert nn==264 and not T and survivors==H.profiles
 print('11-site profiles',nn,'verified',nn-len(survivors),'survive',survivors,'weights',cc)
def hist():
 T={i:(c,d,ys)for i,c,d,ys in archive('hist')};i=0;counts=Counter();weights=0;tails={}
 for p,o in H.cases():
  for F in H.full(p,o):
   if i not in T:counts[p,-1]+=1;tails[i]=F
   else:
    c,d,ys=T.pop(i);A,t,U,u,bd=model.LP(F,c);R=vstack([A,U],format='csc');ub=[v for _,v in bd]
    assert all(z==0 for z,v in bd)and exact(R,t+u,len(t),ub,d,ys),(i,c,d)
    weights+=len(ys);counts[p,c]+=1
   i+=1
 assert not T and i==1302 and counts==Counter({(0,0):1000,(1,0):54,(2,0):207,(0,1):24,(1,1):2,(2,1):11,(0,-1):2,(1,-1):1,(2,-1):1})
 print('histograms',i,'checked',sum(n for (p,c),n in counts.items()if c>=0),'weights',weights,'by type',sorted(counts.items()))
 assert set(tails)=={512,821,1052,1197}
 def transform(G,g,d):
  R=Counter()
  for n,m,r,c,w,v in G:
   k=(g+d*c)%4 if c>=0 else -1
   if r=='L' and d==-1:k=(k-1)%4
   mask=sum(1<<((g+d*j)%4)for j in range(4)if m>>j&1)
   R[r,k,mask,w,v]+=n
  return R
 assert transform(tails[512],0,-1)==transform(tails[821],0,1)
 F=tails[1197];sq=0;far=0
 for n,m,r,c,w,v in F:
  a=1 if r=='C' else -2 if r=='L' else -1 if r=='v' else 0
  for h in (0,1):a-=int(r=='C' and (h-c)%2==1)-(m>>h&1)
  sq+=n*a*a
  if r=='f' and w==-2 and m==3:far+=n;assert a==2
 assert (sq,far,sq+50-56)==(36,2,30)
 print('tail 1197 -> charge -2 norm 30; 512=821 by reflection; distinct necessary populations 512 and 1052')
if __name__=='__main__':root();hist()
