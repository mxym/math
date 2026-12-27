from pathlib import Path
import json,sys
from collections import Counter
import numpy as np
# Use published fee, projected-norm, and walk-moment matrices; do not run their m=0 main.
loc=Path(sys.argv[5])
ns={};exec((loc/'verify.py').read_text().rsplit("\nif __name__=='__main__':",1)[0],ns)
data,walk,dec,m,make35,getmom=[ns[x]for x in ['data','walk','dec','m','make35','getmom']]
# Four signed boards; verify the single-anchor cap relaxation, not the old m=0 hypothesis.
def expanded(B,rr,e,t,ms):
 tt=data(B,rr,e,t,ms);E,b,K,d,ne,ids=walk(B,rr,None,tt,t)
 n=len(tt[1]);nc=(len(b)-n)//3;assert n+3*nc==len(b)
 sz=[0]+[q[2]for q in B];V=[(0,0)]+[tuple(q[:2])for q in B];cap=[]
 for i in range(1,len(V)):
  op=tuple(-h%7 for h in V[i])
  if op in V and i<V.index(op):cap.append(min(sz[i],sz[V.index(op)]))
 assert len(cap)==nc
 return E[:,ids].astype(np.int64),b.astype(np.int64),K[ids],ne,ids,n,nc,cap
def check(A,b,ne,y):
 v=np.zeros(len(b),dtype=np.int64);seen=set()
 for i,z in y:
  assert type(i)==int and 0<=i<len(v)and i not in seen and type(z)==int
  v[i]=z;seen.add(i)
 assert np.min(v[ne:],initial=0)>=0 and max(abs(int(q))for q in v)*len(v)*max(int(abs(A).max()),int(abs(b).max()))<2**62
 assert np.max(v@A)<=0 and v@b>0
 return v
def dispatch(B,rr,mt,e,t,ms,old,new):
 A,b,K,ne,ids,n,nc,cap=expanded(B,rr,e,t,ms);N=len(ids);key=f'{e},{t}'
 if old is not None:
  y=check(A,b,ne,old)
  penalties=sorted([int(y[n+3*i+1]+y[n+3*i+2])for i in range(nc)for _ in range(cap[i])],reverse=True)
  mar=int(y@b)-sum(penalties[:8]);assert mar>0
  return Counter(old=1),mar
 Z=np.zeros((len(b),nc),dtype=np.int64)
 for i in range(nc):Z[n+3*i+1,i]=Z[n+3*i+2,i]=1
 A=np.vstack((np.hstack((A,Z)),np.r_[np.zeros(N,dtype=np.int64),-np.ones(nc,dtype=np.int64)]));b=np.r_[b,-8]
 if isinstance(new,list):
  v=check(A,b,ne,new);return Counter(new=1),int(v@b)
 rec=dec(new);ans=Counter(tree=1);seen=set();cst=[]
 def do(q,cond):
  key=repr(cond);assert key not in seen and key in rec;seen.add(key);item=rec[key]
  if item==0:assert set(K[q])!=set(K);ans['empty']+=1;return
  if isinstance(item,list):
   J=np.r_[q,np.arange(N,N+nc)];add=[np.r_[mt[zz][4][ids[q]],np.zeros(nc,dtype=np.int64)] for zz,norm in cond]
   A0=np.vstack([A[:ne,J],*add,A[ne:,J]]);b0=np.r_[b[:ne],[norm for zz,norm in cond],b[ne:]].astype(np.int64)
   y=check(A0,b0,ne+len(cond),item);cst.append(int(y@b0));ans['leaf']+=1;return
  zz=tuple(item['t']);assert zz in mt and zz not in dict(cond);L,H,tot,allows,_=mt[zz];ans['branch']+=1
  for norm in allows:do(q[(L[ids[q]]<=norm)&(H[ids[q]]<=tot-norm)],cond+[(zz,norm)])
 do(np.arange(N),[]);assert set(rec)==seen;return ans,min(cst)
def solve(boards,mom,original,new):
 tot=Counter();cst=[]
 for ix in [1748,1961,1970,2027]:
  B=boards[ix];*rr,mt=m.augmented(B);pold=dec(original['raw'][str(ix)])
  cnt=0
  for (e,t),ms in sorted(mom.items()):
   if e-t<=114 or (e-t==115 and (e,t)!=(119,4)):continue
   k=f'{ix},{e},{t}';old=pold.get(f'{e},{t}');n=new['direct'].get(k,new['trees'].get(k))
   if n is not None:old=None
   else:assert isinstance(old,list)
   st,c=dispatch(B,rr,mt,e,t,ms,old,n);tot.update(st);cst.append(c);cnt+=1
  assert cnt==11
 print(tot,'minimum strict RHS after cap allowance',min(cst))
 assert tot==dict(old=38,new=3,tree=3,branch=10,leaf=28,empty=1)
 print('PASS w=0 must have a negative p-H-H triangle; in particular t=8 impossible for w=0. Not whole m1 or E212.')

if __name__=='__main__':
 boards=make35();assert len(boards)==2046
 solve(boards,getmom(),json.loads((loc/'prices.json').read_text()),json.loads((Path(__file__).parent/'prices.json').read_text()))
