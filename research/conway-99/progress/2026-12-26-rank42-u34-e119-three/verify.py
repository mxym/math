from importlib.util import spec_from_file_location as sp,module_from_spec as mod
from pathlib import Path
import sys
P=Path(sys.argv[1])
def load(n,p):
 s=sp(n,p);m=mod(s);s.loader.exec_module(m);return m
m=load('prior',P/'verify.py'); r=load('rad',(Path(sys.argv[2])/'verify.py'))
import inspect
z=inspect.getsource(r.orient).replace('32**','64**');exec(z,r.__dict__)
def make34(rad,sign=False):
 raw=list(r.uns(34,rad));U=[];seen=set()
 for f in raw:
  li=[0]*24
  for v,c in f:li[r.PR.index(v)]=c
  t=tuple(li)
  if t in seen:continue
  orb={r.rotindex(t,j)for j in r.rot};seen.update(orb);U.append(min(orb))
 print('34unor',rad,len(raw),len(U),flush=True)
 if sign:return r.orient(U,m.db()['scalar'])

from collections import Counter
from itertools import product,combinations_with_replacement
from functools import cache
from math import lcm
X=[(x,y)for x,y in product(range(7),repeat=2)if (x*x+y*y)%7==6];base=[v for v in X if v<tuple(-a%7 for a in v)]
def get(B):
 H={(a,b):n for a,b,n in B if (a*a+b*b)%7==6}
 rare=tuple(sorted(v for a,b,n in B if (a*a+b*b)%7!=6 for v in [(a,b)]*n))
 dd=tuple(H.get(v,0)-H.get(tuple(-c%7 for c in v),0)for v in base)
 return rare,dd
import numpy as np
@cache
def shelf(R,ww=1):
 W=np.array([w for w in product(range(-ww,ww+1),repeat=4)if any(w)],np.int32);tari=np.array([0,1,2,3] if ww==1 else [0,1,2,3,4,6],np.int32)
 H={v:(i,1)for i,v in enumerate(base)};H.update({tuple(-a%7 for a in v):(i,-1)for i,v in enumerate(base)})
 rare=tuple(sorted(set(R)));U=tuple(sorted(set(R)|set(H)|{(0,0)}));labs=[];Q=[];ZZ=[];nums=[];ir=[];rc=Counter(R)
 for v in combinations_with_replacement(U,4):
  if any(sum(t[j]for t in v)%7 for j in (0,1)):continue
  occ=Counter(v);z=occ[0,0]
  if z>2 or any(occ[c]>rc[c] for c in rare):continue
  q=[0]*4
  for c in v:
   if c in H:i,sg=H[c];q[i]+=sg
  acts=[j for j,c in enumerate(rare) if c in v];m=sum(occ[c] for c in rare)
  if not m:assert not any(q);continue
  Q.append(q);ZZ.append(z);nums.append(m);ir.append(acts)
 V=W@np.array(Q,np.int32).T;M=12//np.array(nums);Z=np.array(ZZ,np.int32);bank=[]
 for p in tari:
  vs=(V+p*Z)*M
  caps=[np.max(vs[:,[i for i,m in enumerate(ir)if j in m]],axis=1)for j in range(len(rare))]
  bank.append(7*sum(c*rc[a]for a,c in zip(rare,caps))-120*p)
 G=np.min(np.array(bank),axis=0)
 return W,G
def test(K,Q,w):
 W,G=shelf(K,w);return bool(np.any(84*(W@Q)>G))

def chart(B):
 z=[]
 for a,b in r.lines:
  h=[2]+[0]*6
  for x,y,n in B:h[(x*a+y*b)%7]+=n
  z.append(min(tuple(h[(k*j)%7]for j in range(7))for k in range(1,7)))
 return tuple(z)

from itertools import combinations_with_replacement
from collections import Counter
from functools import cache
import numpy as np

import zlib,base64,json
@cache
def qmat(d):
 Q=np.array([list(Counter(u)[q]for q in range(7))for u in combinations_with_replacement(range(7),d)],np.int16).T
 return Q,np.array([0,1,2,3,4,5,6],np.int16)@Q%7
def EQdata(h,aug=True):
 h=np.array(h,np.int16);Q0=[];K0=[]
 for i in range(-1,7):
  if i>=0 and not h[i]:continue
  q,w=qmat(4 if i<0 else 7);ub=h.copy()
  if i>=0:ub[i]-=1
  q=q[:,(w==(0 if i<0 else i*3%7))&np.all(q<=ub[:,None],axis=0)]
  if not q.shape[1]:return 'empty',
  Q0.append(q);K0.extend([i]*q.shape[1])
 Q=np.concatenate(Q0,axis=1);K=np.array(K0,np.int16);eq=[];rhs=[];ib=[];cb=[];mask=np.ones(len(K),bool)
 def add(x,b):eq.append(x);rhs.append(b)
 ids=np.flatnonzero(h);kn=np.maximum(0,K)
 for i in [-1,*ids]:add(K==i,63 if i<0 else h[i])
 for j in ids:add(Q[j],14*h[j])
 for j in ids:
  for i in ids:
   if i>=j:break
   add((K==i)*Q[j]-(K==j)*Q[i],0)
 for i in ids:
  for j in ids:
   if j>i:break
   if i==j:add(Q[i]*(Q[i]-1)+(K==i)*Q[i],2*int(h[i])*(h[i]-1))
   else:add(Q[i]*Q[j]+(K==i)*Q[j],2*int(h[i])*h[j])
 if aug:
  for k in (1,2,3):
   u=(np.arange(7)*k+3)%7-3;ce=u[kn];a=int(u@h)//7; assert int(u@h)%7==0
   w2=int((u*u)@h);zzlow,zhu=m.norms(a,w2%7);tot=w2+4*a*a
   numer=u@Q+4*ce;assert not np.any(numer%7)
   z=numer//7;y=ce-z;yl=np.full(len(K),zzlow,np.int32);zl=np.full(len(K),zhu,np.int32)
   for b in [-2,-1,1,2]:
    yy,zz=m.norms(a-b,w2%7)
    yl=np.maximum(yl,yy+2*b*(7*y+2*a)-23*b*b);zl=np.maximum(zl,zz+2*b*(7*z+2*a)-30*b*b)
   yvs=range(zzlow,tot-zhu+1,14)
   if not len(yvs):return 'empty',
   mask &= np.any([(yl<=v)&(zl<=tot-v)for v in yvs],axis=0)
   ib+= [y*y,-y*y];cb +=[zzlow,zhu-tot]
 ec=len(eq);R=np.array(eq+ib,np.int64)[:,mask];rhs=np.array(rhs+cb,np.int64)
 if set(K[mask])!=set(K):return 'empty',
 return R,rhs,ec,K[mask]

from itertools import combinations_with_replacement,combinations,product
from functools import cache
import numpy as np, json,zlib,base64
from collections import Counter
@cache
def cuts(n,d):
 Q=np.array([np.bincount(x,minlength=n) for x in combinations_with_replacement(range(n),d)],np.int8)
 return Q
def Pdata(B,aug=True,cond=None,meta=False):
 if cond is None:cond={}
 V=np.array([[0,0]]+[[x,y]for x,y,n in B],np.int16);N=np.array([2]+[n for x,y,n in B],np.int16);nj=len(N);Q=[];K=[];mk=V[:,0]*7+V[:,1]
 for deg in [4,7]:
  T=cuts(nj,deg);T=T[np.all(T<=N,axis=1)];U=(T@V)%7
  if deg==4:
   pp=T[(U[:,0]==0)&(U[:,1]==0)]
   if not len(pp):return 'empty',
   K.extend([-1]*len(pp));Q.append(pp)
  else:
   pix=(U[:,0]*5%7)*7+(U[:,1]*5%7)
   for i,c in enumerate(mk):
    pp=T[(pix==c)&(T[:,i]<N[i])]
    if not len(pp):return 'empty',
    K.extend([i]*len(pp));Q.append(pp)
 Q=np.concatenate(Q).T.astype(np.int16);K=np.array(K,np.int16);cex=np.maximum(K,0)
 eq=[];b=[];ie=[];rhs=[];mask=np.ones(len(K),bool);data={}
 def add(arr,v):eq.append(arr);b.append(int(v))
 for i,n in enumerate([63,*N]):add(K==i-1,n)
 for i in range(nj):add(Q[i],14*N[i])
 for i,j in combinations(range(nj),2):add((K==i)*Q[j]-(K==j)*Q[i],0)
 for i in range(nj):
  for j in range(i+1):
   if i==j:add(Q[i]*(Q[i]-1)+(K==i)*Q[i],2*int(N[i])*(N[i]-1))
   else:add(Q[i]*Q[j]+(K==i)*Q[j],2*int(N[i])*N[j])
 if aug:
  for tx,ty in [(1,j)for j in range(7)]+[(0,1)]:
   phi=(V[:,0]*tx+V[:,1]*ty)%7
   for k in (1,2,3):
    u=(phi*k+3)%7-3;ce=u[cex];a=int(u@N)//7; assert int(u@N)%7==0;s2=int((u*u)@N);lo,hi=m.norms(a,s2%7);tot=s2+4*a*a
    val=u@Q+4*ce;assert not np.any(val%7)
    z=val//7;y=ce-z;yl=np.full(len(K),lo,np.int16);zl=np.full(len(K),hi,np.int16)
    for f in (-2,-1,1,2):
     p,q=m.norms(a-f,s2%7);yl=np.maximum(yl,p+2*f*(7*y+2*a)-23*f*f);zl=np.maximum(zl,q+2*f*(7*z+2*a)-30*f*f)
    ls=tuple(range(lo,tot-hi+1,14))
    if not ls:return 'empty',
    mask &= np.any([(yl<=v)&(zl<=tot-v)for v in ls],axis=0)
    if (tx,ty,k)in cond:
     v=cond[tx,ty,k];assert v in ls;mask&=(yl<=v)&(zl<=tot-v);add(y*y,v)
    if meta:data[tx,ty,k]=(yl,zl,tot,ls,y*y)
    ie.extend([y*y,-y*y]);rhs.extend([lo,hi-tot])
 if set(K[mask])!=set(K):return 'empty',
 D=(np.array(eq+ie,np.int16)[:,mask],np.array(b+rhs,np.int64),len(eq),K[mask])
 return (D,{a:(x[mask],y[mask],z,q,w[mask]) for a,(x,y,z,q,w)in data.items()}) if meta else D

def Physical(B,aug=True,cond=None,meta=False,phys=True):
 if cond is None:cond={}
 V=np.array([[0,0]]+[[x,y]for x,y,n in B],np.int16);N=np.array([2]+[n for x,y,n in B],np.int16);nj=len(N);Q=[];K=[];mk=V[:,0]*7+V[:,1]
 for deg in [4,7]:
  T=cuts(nj,deg);T=T[np.all(T<=N,axis=1)];U=(T@V)%7
  if deg==4:
   pp=T[(U[:,0]==0)&(U[:,1]==0)]
   if not len(pp):return 'empty',
   K.extend([-1]*len(pp));Q.append(pp)
  else:
   pix=(U[:,0]*5%7)*7+(U[:,1]*5%7)
   for i,c in enumerate(mk):
    pp=T[(pix==c)&(T[:,i]<N[i])]
    if not len(pp):return 'empty',
    K.extend([i]*len(pp));Q.append(pp)
 Q=np.concatenate(Q).T.astype(np.int16);K=np.array(K,np.int16);cex=np.maximum(K,0)
 eq=[];b=[];ie=[];rhs=[];mask=np.ones(len(K),bool);data={}
 def add(arr,v):eq.append(arr);b.append(int(v))
 for i,n in enumerate([63,*N]):add(K==i-1,n)
 for i in range(nj):add(Q[i],14*N[i])
 for i,j in combinations(range(nj),2):add((K==i)*Q[j]-(K==j)*Q[i],0)
 for i in range(nj):
  for j in range(i+1):
   if i==j:add(Q[i]*(Q[i]-1)+(K==i)*Q[i],2*int(N[i])*(N[i]-1))
   else:add(Q[i]*Q[j]+(K==i)*Q[j],2*int(N[i])*N[j])
 if phys:
  ep=np.array([[0,8,2,10,4,12,6][int(v@v%7)]for v in V]);lb=-(ep[:,None]+ep)//2;sig=lb+(V@V.T-lb)%7;tau=lb-4+(V@V.T-lb+4)%7
  ll=np.sum(sig[cex].T*Q,axis=0)*(K>=0);p=np.maximum(0,(ll+4*ep[cex])//7)*(K>=0);tt=(p+1)//2;el=np.sum(((sig[cex]-tau[cex])//7).T*Q,axis=0);mask&=(K<0)|((el>=p)&(tt<=4));ie.append(-tt);rhs.append(-12)
  mx=0;tar=[0,-6,2,10,4,12,6]
  for i,j,l in combinations_with_replacement(range(nj),3):
   if any(N[h]<cnt for h,cnt in Counter((i,j,l)).items()):continue
   v=V[i]+V[j]+V[l]; mx=max(mx,sig[i,j]+sig[j,l]+sig[i,l]+(ep[i]+ep[j]+ep[l]-tar[int(v@v%7)])//2)
  ie.append(-ll);rhs.append(848-8*mx)
 if aug:
  for tx,ty in [(1,j)for j in range(7)]+[(0,1)]:
   phi=(V[:,0]*tx+V[:,1]*ty)%7
   for k in (1,2,3):
    u=(phi*k+3)%7-3;ce=u[cex];a=int(u@N)//7; assert int(u@N)%7==0;s2=int((u*u)@N);lo,hi=m.norms(a,s2%7);tot=s2+4*a*a
    val=u@Q+4*ce;assert not np.any(val%7)
    z=val//7;y=ce-z;yl=np.full(len(K),lo,np.int16);zl=np.full(len(K),hi,np.int16)
    for f in (-2,-1,1,2):
     p,q=m.norms(a-f,s2%7);yl=np.maximum(yl,p+2*f*(7*y+2*a)-23*f*f);zl=np.maximum(zl,q+2*f*(7*z+2*a)-30*f*f)
    ls=tuple(range(lo,tot-hi+1,14))
    if not ls:return 'empty',
    mask &= np.any([(yl<=v)&(zl<=tot-v)for v in ls],axis=0)
    if (tx,ty,k)in cond:
     v=cond[tx,ty,k];assert v in ls;mask&=(yl<=v)&(zl<=tot-v);add(y*y,v)
    if meta:data[tx,ty,k]=(yl,zl,tot,ls,y*y)
    ie.extend([y*y,-y*y]);rhs.extend([lo,hi-tot])
 if set(K[mask])!=set(K):return 'empty',
 D=(np.array(eq+ie,np.int16)[:,mask],np.array(b+rhs,np.int64),len(eq),K[mask])
 return (D,{a:(x[mask],y[mask],z,q,w[mask]) for a,(x,y,z,q,w)in data.items()}) if meta else D

def check(d,price):
 if price==0:
  assert d[0]=='empty' if len(d)==1 else False;return
 E,b,k,K=d;w=[0]*len(b)
 for j,z in price:assert 0<=j<len(w) and w[j]==0;w[j]=z
 assert min(w[k:],default=0)>=0
 up=max(int(abs(E).max()),int(abs(b).max()))*max(map(abs,w))*len(w)
 v=np.array(w,np.int64 if up<2**62 else object)
 assert np.max(v@E)<=0 and v@b>0
def decode(s):return json.loads(zlib.decompress(base64.b64decode(s)))
def cover(which,raw):
 rd=r.vec(0,34,212)[which];bb=make34(rd,True);n0=[41275,45031][which-2];assert len(bb)==n0;cnt=Counter()
 scal={tuple(map(int,k.split(','))):p for k,p in decode(raw['scalar']).items()}
 for h,p in scal.items():check(EQdata(h),p)
 P0={}
 for s in raw['blocks']:
  price=decode(s);assert not(set(P0)&set(price));P0.update(price)
 live=[]
 for i,B in enumerate(bb):
  R,D=get(B)
  if 7*sum(map(abs,D))>21*len(R)-10:cnt['l1']+=1;continue
  if test(R,D,1):cnt['directions1']+=1;continue
  if test(R,D,2):cnt['directions2']+=1;continue
  if any(h in scal for h in chart(B)):cnt['scalar']+=1;continue
  if str(i) in P0:check(Pdata(B),P0.pop(str(i)));cnt['plane']+=1;continue
  if str(i) in raw.get('physical',{}):check(Physical(B),decode(raw['physical'][str(i)]));cnt['physical']+=1;continue
  live.append(i)
 assert not P0
 print('exact complete signed mother',rd,cnt,'still open',live,flush=True)
 assert (cnt['l1'],cnt['directions1'],cnt['directions2'],cnt['scalar'])==[(38861,1809,0,398),(37645,6205,30,727)][which-2]
 return live
if __name__=='__main__':
 C=json.loads((Path(__file__).parent/'prices.json').read_text())
 for k in [2,3]:
  live=cover(k,C[str(k)])
  assert live==([37789,42745,43829] if k==3 else [])
