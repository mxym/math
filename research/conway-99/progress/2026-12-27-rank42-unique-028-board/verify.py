import itertools as I,numpy as np
from functools import lru_cache
from collections import Counter
S0=np.array(list(I.product((-1,0,1), repeat=2)),int)
# row-major (-,-),(-,0),(-,+),(0,-),(0,0),(0,+),(+,-),(+,0),(+,+)
def boards():
 out={}
 for z,dot in ((0,7),(1,0),(2,7),(3,0)):
  K=7-z
  for a,b,x in I.product(range(K+1),range(K+1),range(15)):
   u=14-a-x;v=14-b-x;y=14-(K-a)-v
   C=np.array([[x,a,u],[b,z,K-b],[v,K-a,y]],int)
   if np.min(C)<0 or list(C.sum(0))!=[14,7,14] or list(C.sum(1))!=[14,7,14] or x+y-u-v!=dot:continue
   imgs=[tuple(G.ravel())for G in (C,C.T,C[::-1,::-1],C.T[::-1,::-1])]
   if not dot:imgs+= [tuple(G.ravel())for G in (C[::-1,:],C[:,::-1],C.T[::-1,:],C.T[:,::-1])]
   out[min(imgs)]=1
 return sorted(out)
@lru_cache(None)
def vec(n,q):
 if n==1:return [(q,)]
 return [(v,)+k for v in range(q+1)for k in vec(n-1,q-v)]
def table(C,e,t):
 n=np.array(C);S=S0[n>0];n=n[n>0];k=len(n);XX=[];cross=[]
 for a in range(k+1):
  own=S[a] if a<k else np.array([0,0])
  vs=[]
  for q in range(0,8+t) if a<k else range(0,10 if e==117 else 9):
   arr=np.array(vec(k,q),np.int16)
   cap=n-(np.arange(k)==a)
   ok=np.all(arr<=cap,axis=1)&np.all(arr@S==-4*own,axis=1)
   for j in range(2):
    if own[j]:ok &= arr[:,S[:,j]==own[j]].sum(1)<=2
   vs.append(arr[ok])
  V=np.vstack(vs)
  if not len(V):return None,a
  Z=np.zeros((len(V),k+1),np.int16);Z[:,a]=1
  XX.append(Z);cross.append(V)
 R=np.vstack(XX);V=np.vstack(cross);ns=np.r_[n,64];q=V.sum(1)
 Eq=[];b=[];Ub=[];d=[]
 def eq(row,num):Eq.append(row);b.append(num)
 def le(row,num):Ub.append(row);d.append(num)
 for i in range(k+1):eq(R[:,i],ns[i])
 for i,j in I.combinations(range(k),2):eq(R[:,i]*V[:,j]-R[:,j]*V[:,i],0)
 for i in range(k):eq(R[:,-1]*V[:,i]-R[:,i]*(14-q),0)
 for i,j in I.combinations_with_replacement(range(k),2):eq(V[:,i]*V[:,j]+R[:,i]*V[:,j],2*n[i]*n[j]+12*n[i]*(i==j))
 eq((1-R[:,-1])*q,2*e)
 le((1-R[:,-1])*np.maximum(q-7,0),3*t)
 for j in range(2):
  for sg in (-1,1):
   ci=R[:,:-1][:,S[:,j]==sg].sum(1);nn=V[:,S[:,j]==sg].sum(1)
   le(ci*nn,10)
 return np.array(Eq+Ub).astype('int64'),np.array(b+d),len(Eq)
import json
from pathlib import Path
prices=json.loads((Path(__file__).parent/'prices.json').read_text())
Bs=boards();assert len(Bs)==24
B0=(5,3,6,4,1,2,5,3,6)
assert Bs[7]==B0 and len(prices)==48
results=Counter();minimum=2**60; nc=0
for record,(e,i) in zip(prices,I.product((117,118),range(24))):
 ee,ii,kind,*rest=record;assert (ee,ii)==(e,i)
 D=table(Bs[i],e,e-117)
 if kind=='open':assert i==7;results['not excluded']+=1;continue
 if kind=='empty':
  assert D==(None,rest[0]) and Bs[i]!=B0;results['empty mandatory class']+=1;continue
 A,h,k=D
 y=np.zeros(len(h),dtype=np.int64)
 for j,v in rest[0]:y[j]=v
 # conservative explicit signed int64 accumulator bound
 assert len(y)*int(max(abs(y)))*max(abs(A).max(),max(abs(h)))<2**62
 assert np.min(y[k:])>=0 and np.min(y@A)>=0 and y@h==kind<0
 minimum=min(minimum,-kind);nc+=A.shape[1];results['strict integer price']+=1
assert results=={'not excluded':2,'empty mandatory class':1,'strict integer price':45}
print('PASS 24 signed-colour boards x 2 edge levels:',results,'strict minimum:',minimum,'columns:',nc)
print('Only necessary board',B0,'; b22, rank-two orthogonal, nine spectra remain before further geometry.')
