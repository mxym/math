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
def ch(B):
 z=[]
 for a,b in r.lines:
  h=[1]+[0]*6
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
def EQlow(h,e,t,MM,aug=True):
 h=np.array(h,np.int16);Q0=[];K0=[]
 for i in range(-1,7):
  if i>=0 and not h[i]:continue
  ms=[2,3,4,5,6]
  if i>=0:ms=[6,7]
  pools=[qmat(d)for d in ms if (d!=1 or i>=0)];q=np.concatenate([v[0]for v in pools],axis=1);w=np.concatenate([v[1]for v in pools]);ub=h.copy()
  if i>=0:ub[i]-=1
  q=q[:,(w==(0 if i<0 else i*3%7))&np.all(q<=ub[:,None],axis=0)]
  if not q.shape[1]:return 'empty',
  Q0.append(q);K0.extend([i]*q.shape[1])
 Q=np.concatenate(Q0,axis=1);K=np.array(K0,np.int16);eq=[];rhs=[];ib=[];cb=[];mask=np.ones(len(K),bool)
 def add(x,b):eq.append(x);rhs.append(b)
 ids=np.flatnonzero(h);kn=np.maximum(0,K)
 for i in [-1,*ids]:add(K==i,64 if i<0 else h[i])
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
 deg=Q.sum(0);v=deg*(K>=0);add(v,2*e)
 for degi,ns in [(2,2),(3,8),(4,45),(5,8),(6,1)]:add((K<0)&(deg==degi),ns)
 for degi,ns in [(6,9),(7,26)]:add((K>=0)&(deg==degi),ns)
 loM,hiM=1598,1598;ib+=[v*v,-v*v,-np.maximum(v-7,0)];cb+=[loM,-hiM,-3*t]
 if e==118:ib+=[-((K<0)&(deg==6)).astype(np.int16)];cb +=[-1]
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
 V=np.array([[0,0]]+[[x,y]for x,y,n in B],np.int16);N=np.array([1]+[n for x,y,n in B],np.int16);nj=len(N);Q=[];K=[];mk=V[:,0]*7+V[:,1]
 for outer,deg in [(True,i)for i in (2,3,4,5,6)]+[(False,6),(False,7)]:
  T=cuts(nj,deg);T=T[np.all(T<=N,axis=1)];U=(T@V)%7
  if outer:
   pp=T[(U[:,0]==0)&(U[:,1]==0)]
   if not len(pp):return 'empty',
   K.extend([-1]*len(pp));Q.append(pp)
  else:
   pix=(U[:,0]*5%7)*7+(U[:,1]*5%7)
   for i,c in enumerate(mk):
    pp=T[(pix==c)&(T[:,i]<N[i])]
    if not len(pp):continue
    K.extend([i]*len(pp));Q.append(pp)
 if set(K)!=set(range(-1,nj)):return 'empty',
 Q=np.concatenate(Q).T.astype(np.int16);K=np.array(K,np.int16);cex=np.maximum(K,0)
 eq=[];b=[];ie=[];rhs=[];mask=np.ones(len(K),bool);data={}
 def add(arr,v):eq.append(arr);b.append(int(v))
 for i,n in enumerate([64,*N]):add(K==i-1,n)
 for i in range(nj):add(Q[i],14*N[i])
 for i,j in combinations(range(nj),2):add((K==i)*Q[j]-(K==j)*Q[i],0)
 for i in range(nj):
  for j in range(i+1):
   if i==j:add(Q[i]*(Q[i]-1)+(K==i)*Q[i],2*int(N[i])*(N[i]-1))
   else:add(Q[i]*Q[j]+(K==i)*Q[j],2*int(N[i])*N[j])
 ds=Q.sum(0)
 for d,ct in [(2,2),(3,8),(4,45),(5,8),(6,1)]:add((K<0)&(ds==d),ct)
 for d,ct in [(6,9),(7,26)]:add((K>=0)&(ds==d),ct)
 if True:
  ep=np.array([[0,8,2,10,4,12,6][int(v@v%7)]for v in V]);lb=-(ep[:,None]+ep)//2;sig=lb+(V@V.T-lb)%7;ll=np.sum(sig[cex].T*Q,axis=0)*(K>=0);mask &= (K<0)|(ll+4*ep[cex]<=0);ie.append(-ll);rhs.append(848)
  for i in range(1,nj):
   for j in range(i+1,nj):
    if np.any((V[i]+V[j])%7):continue
    caps=(K<0)&(ds==2)&(Q[i]>0)&(Q[j]>0)
    ie.append(-caps.astype(np.int16));rhs.append(-min(N[i],N[j]))
    if min(ep[i],ep[j])<=6 or 10 in(ep[i],ep[j]):
     ie.extend([((K==i)&(Q[j]>0)).astype(np.int16)-caps,((K==j)&(Q[i]>0)).astype(np.int16)-caps]);rhs.extend([0,0])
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


def check(D,p):
 if p==0:assert len(D)==1 and D[0]=='empty';return
 E,b,k,K=D;w=[0]*len(b)
 for i,z in p:
  assert 0<=i<len(w)and not w[i]and isinstance(z,int);w[i]=z
 lim=max(int(abs(E).max()),int(abs(b).max()))*sum(map(abs,w));w=np.array(w,np.int64 if lim<2**62 else object)
 assert min(w[k:],default=0)>=0 and int(max(w@E))<=0 and int(w@b)>0

def decode(z):return json.loads(zlib.decompress(base64.b64decode(z)))


from pathlib import Path
Fs=[5423,10475,41275,45031];fix=[240,431,2201,2858];ex=[[ ],[ ],[35050],[18832,37155,37789,42492,42499,42634,42642,42745,43829,43884]]
def main():
 d=Path(__file__).parent;SC=json.loads((d/'scalar.json').read_text());sc={}
 for z in SC.values():
  q=decode(z);assert not set(q)&set(sc);sc.update(q)
 sc={tuple(map(int,k.split(','))):v for k,v in sc.items()}
 F=int(sys.argv[3]) if len(sys.argv)>3 else -1
 if F==-1:
  for h,v in sc.items():check(EQlow(h,118,0,{}),v)
  print('strict complete scalar charts',len(sc),flush=True)
 for f in range(4) if F==-1 else (F,):
  B=make34(r.vec(0,34,212)[f],True);assert len(B)==Fs[f];rem=[j for j,b in enumerate(B) if not any(c in sc for c in ch(b))];assert len(rem)==fix[f];q={}
  for z in json.loads((d/('plane%d.json'%f)).read_text()).values():
   v=decode(z);assert not set(v)&set(q);q.update(v)
  assert set(q)=={str(j)for j in rem if j not in ex[f]} and set(ex[f])<=set(rem)
  for j,v in q.items():check(Pdata(B[int(j)]),v)
  print('family',f,'mother/scalar residual/direct plane/rest',len(B),len(rem),len(q),ex[f],flush=True)
 print('PASS 102204 -> 5730 -> eleven signed IDs' if F==-1 else 'PASS selected family; verify remaining families and scalar certificates separately')
if __name__=='__main__':main()
