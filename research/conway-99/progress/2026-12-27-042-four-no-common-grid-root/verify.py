import itertools as it,numpy as np, collections,sys
P=list(it.permutations(range(3)));N=27
def core(tpars):
 A=np.zeros((N,N),int)
 def ed(i,j): A[i,j]=A[j,i]=1
 def mt(i,j,p=(0,1,2)):
  for k,v in enumerate(p):ed(3*i+k,3*j+v)
 for i in range(9):
  for t in range(3):ed(3*i+t,3*i+((t+1)%3))
 # 0=root; indices A1 B2 A2 B1 B3 B4 A3 A4 = 1 .. 8
 for j in range(1,5):mt(0,j)
 mt(1,2);mt(3,4)
 # B3,B4 label by A1; A3,A4 label by B2
 for i in (5,6):mt(i,1)
 for i in (7,8):mt(i,2)
 e=((5,3),(6,3),(7,4),(8,4),(5,8),(6,7))
 for (i,j),p in zip(e,tpars):mt(i,j,P[p])
 return A
cats=[(1,3,7,8),(2,4,5,6), # negative (++) positive(--)
 (1,4),(1,4,5,7),(1,4,6,8), #mixed 1,13,14
 (2,3),(2,3,5,7),(2,3,6,8), #mixed 2,23,24
 (0,),(0,5,7),(0,6,8),(0,5,6,7,8)] # D leftover,3,4,34
tots=[9,9,9,3,3,9,3,3,3,9,9,3]
def allwords():
 V=[];ty=[]
 for i,c in enumerate(cats):
  for ks in it.product(range(3),repeat=len(c)):
   x=np.zeros(N,int);x[[3*p+k for p,k in zip(c,ks)]]=1;V.append(x);ty.append(i)
 return np.array(V),np.array(ty)
V,ty=allwords();ix,iy=np.triu_indices(N)
R=np.vstack((V[:,ix].T*V[:,iy].T,[(ty==i)for i in range(len(cats))]))
def orbits():
 pars=np.array(list(it.product(range(6),repeat=6)),dtype=int);num=len(pars); mult=np.array([[P.index(tuple(p[k] for k in q))for q in P]for p in P]);inv=np.array([next(i for i in range(6)if mult[j,i]==0)for j in range(6)]);base=6**np.arange(5,-1,-1);edge={}
 def put(i,j,v):edge[i,j]=v;edge[j,i]=inv[v]
 for j in range(1,5):put(0,j,0)
 for i,j in ((1,2),(3,4),(5,1),(6,1),(7,2),(8,2)):put(i,j,0)
 e=((5,3),(6,3),(7,4),(8,4),(5,8),(6,7))
 for i,(u,v)in enumerate(e):put(u,v,pars[:,i])
 # symbolic fibers: (sign,index) P=0 special.
 names=[(0,0),(1,1),(-1,2),(1,2),(-1,1),(-1,3),(-1,4),(1,3),(1,4)]
 def act(ro,ss,i12,i34):
  vix={1:2,2:1}if i12 else{};vix.update({3:4,4:3}if i34 else{})
  f=[names.index((s*ss,vix.get(i,i))) for s,i in names]
  g=[ro]*9
  for i,j in [(0,1),(0,2),(0,3),(0,4),(1,5),(1,6),(2,7),(2,8)]:g[j]=mult[edge[f[i],f[j]],g[i]]
  return sum(base[l]*mult[inv[g[j]],mult[edge[f[i],f[j]],g[i]]]for l,(i,j)in enumerate(e))
 idx=np.arange(num);mn=idx.copy()
 for ro,ss,i12,i34 in it.product(range(6),(1,-1),(0,1),(0,1)):mn=np.minimum(mn,act(ro,ss,i12,i34))
 assert np.array_equal(mn[mn],mn);return pars,mn
def getinfo(pars):
 A=core(pars);Q=12*np.eye(N,dtype=int)+2-A-A@A
 if Q.min()<0:return None
 ok=~(np.any(V@A>2-V,axis=1));z=(Q[ix,iy]==0);ok&=~R[:len(ix)][z].any(axis=0)
 b=np.r_[Q[ix,iy],tots]
 return A,V[ok],ty[ok],R[:,ok],b
from math import comb
def ipsearch(xx,bb,v,cap=None,solution=None,explicit=None,ovcap=2):
 # Remove duplicate equations and zero rows.
 sel=np.any(xx,axis=1);
 if np.any(bb[~sel]):return 1,0,0,None
 X=xx[sel].astype(np.int16);b=bb[sel].astype(np.int16)
 eq,ii=np.unique(X,axis=0,return_index=True);br=b[ii];
 if not np.array_equal(br[np.unique(X,axis=0,return_inverse=True)[1]],b):return 1,0,0,None
 X=eq;b=br;rows=[np.flatnonzero(c) for c in X];cols=[np.flatnonzero(x) for x in X.T]
 ub=np.min(np.where(X,b[:,None],124),axis=0)
 overlap=v@v.T;incomp=(overlap>ovcap);ub=np.minimum(ub,np.where(incomp.diagonal(),1,99));np.fill_diagonal(incomp,False)
 if explicit is not None:ub=np.minimum(ub,explicit)
 nnode=0;nsol=0;exitcount=0;example=None
 def find(ll,uu):
  nonlocal nnode,nsol,exitcount,example
  nnode+=1
  if cap is not None and nsol>=cap:return
  while True:
   lo=X@ll;hi=X@uu
   if np.any(lo>b)or np.any(hi<b):return
   l2=np.amax(np.where(X,b[:,None]-hi[:,None]+uu[None,:],0),axis=0);l2=np.maximum(ll,l2)
   if (incomp[l2>0]).any(axis=0).any():u0=np.where(incomp[l2>0].any(axis=0),0,uu)
   else:u0=uu
   u2=np.amin(np.where(X,b[:,None]-lo[:,None]+ll[None,:],124),axis=0);u2=np.minimum(u0,u2)
   if np.any(u2<l2):return
   if np.array_equal(ll,l2)and np.array_equal(uu,u2):break
   ll,uu=l2,u2
  fr=ll<uu
  if not fr.any():
   nsol+=1
   if solution is not None and solution(ll):exitcount+=1;example=ll
   return
  d=hi-lo;gap=np.minimum(b-lo,hi-b);nx=X@fr.astype(int)
  # choose a minimal exact row stage; cheap bit cost heuristic
  cand=np.flatnonzero(nx)
  score=[int(gap[r])*int(nx[r]).bit_length() for r in cand];ii=cand[int(np.argmin(score))]
  jj=[j for j in rows[ii]if fr[j]];cn=[sum(2520//int(nx[r]) for r in cols[j]if nx[r]) for j in jj];j=jj[int(np.argmax(cn))]
  a=ll[j];t=uu[j]
  for val in range(int(a),int(t)+1):
   ll1=ll.copy();uu1=uu.copy();ll1[j]=uu1[j]=val;find(ll1,uu1)
   if cap is not None and nsol>=cap:break
 find(np.zeros(X.shape[1],np.int16),ub.astype(np.int16))
 return nnode,nsol,exitcount,example
def localclose(A,v,t,l,keep=False):
 W=np.repeat(v,l,axis=0);T=np.repeat(t,l);n=len(W);s=len(A)
 L=np.block([[A,W.T],[W,np.zeros((n,n),int)]]).astype(np.int16)
 H=L.copy();H[s:,s:]=np.ones((n,n),np.int16)-np.eye(n,dtype=np.int16)
 # No restriction on adjacency between the three possible rung-cap sites.
 def go(L,H):
  core=2+12*np.eye(len(L),dtype=int)
  for phase in range(10000):
   l2=L@L;h2=H@H
   if np.any((l2+L>core)|(h2+H<core)):return True,phase,'inc'
   nL=L.copy();nH=H.copy()
   nH[(l2==core)&(L==0)]=0
   nL[(h2+H==core)&(H==1)]=1
   # lower saturation excludes any new common candidate k; upper saturation fixes all potential common k.
   tight=(L+l2)==core;full=(H+h2)==core
   nH[(L==0)&((tight.astype(np.int16)@L)>0)]=0
   nL[(H!=0)&((full.astype(np.int16)@H)>0)]=1
   dt=np.diag(tight);nH[dt]=np.minimum(nH[dt],L[dt]);dt=np.diag(full);nL[dt]=np.maximum(nL[dt],H[dt])
   nL=np.maximum(nL,nL.T);nH=np.minimum(nH,nH.T)
   if np.any(nL>nH):return True,phase,'bounds'
   if np.array_equal(nL,L)and np.array_equal(nH,H):return False,phase,int(sum((nL!=nH).flat)//2)
   L,H=nL,nH
 return go(L,H)
def edgepairs(A,v,l):
 ind=np.repeat(np.arange(len(v)),l);w=v[ind];s=len(w)
 need=2-w-w@A;need=np.c_[need,14-w.sum(axis=1)]
 v1=np.c_[w,np.ones(s,int)]
 forb=(need==0).astype(int)@v1.T>0
 ok=(w@w.T<=1)&~forb&~forb.T
 i,j=np.nonzero(np.triu(ok,1))
 return i,j,v1,need
def margin(y,system):
 i,j,v,b=system
 yy=np.array(y,dtype=np.int64).reshape(b.shape)
 cost=(yy[i]*v[j]).sum(axis=1)+(yy[j]*v[i]).sum(axis=1)
 return int((yy*b).sum()-np.maximum(cost,0).sum())
def fastprice(system):
 from scipy.sparse import coo_matrix
 i,j,v,b=system;h=v.shape[1];rows=[];cols=[]
 for k,(s,t) in enumerate(zip(i,j)):
  for f,g in ((s,t),(t,s)):
   go=np.flatnonzero(v[g]);rows.extend((h*f+go).tolist());cols.extend([k]*len(go))
 Q=coo_matrix((np.ones(len(rows)),(rows,cols)),shape=(b.size,len(i))).tocsr();bb=b.ravel()
 c=1/np.maximum(1,np.sqrt(np.asarray(Q.getnnz(axis=1))));M=Q.multiply(c[:,None]).tocsr();tf=bb*c
 MT=M.T.tocsr()
 # Safe Lipschitz upper bound improves with row-preconditioning.
 lp=float(np.max(MT@(M@np.ones(len(i)))));vv=np.zeros(len(i));ex=vv.copy()
 for it0 in range(1,40001):
  r=tf-M@ex;old=vv;vv=np.clip(ex+(MT@r)/lp,0,1);ex=vv+((it0-1)/(it0+2))*(vv-old)
  if it0%80==0:
   y=c*(tf-M@vv);au=MT@(y/c)
   if y@bb-np.maximum(au,0).sum()>1.e-7:
    ma=np.max(np.abs(y))
    for scale in (1,2,3,4,8,16,32,64,128,256,512,1024,4096,16384,65536,262144,1048576,8388608):
     p=np.rint(y/ma*scale).astype(np.int64)
     if margin(p,system)>0:return [int(k)for k in p],it0
 return None,it0

def slowprice(system):
 from scipy.sparse import coo_matrix,eye,hstack
 from scipy.optimize import linprog
 i,j,v,b=system;h=v.shape[1];rows=[];cols=[]
 for k,(s,t) in enumerate(zip(i,j)):
  for f,g in ((s,t),(t,s)):
   go=np.flatnonzero(v[g]);rows.extend((h*f+go).tolist());cols.extend([k]*len(go))
 q=coo_matrix((np.ones(len(rows),int),(rows,cols)),shape=(b.size,len(i))).tocsr(); b=b.ravel()
 use=(np.asarray(q.getnnz(axis=1)).ravel()>0)|(b!=0);qq=q[use];bb=b[use];n=len(bb)
 eye1=eye(n,format='csr');a=hstack((qq,eye1,-eye1),format='csr')
 res=linprog(np.r_[np.zeros(len(i)),np.ones(2*n)],A_eq=a,b_eq=bb,bounds=[(0,1)]*len(i)+[(0,None)]*(n*2),method='highs')
 assert res.success
 if res.fun<1e-8:return None
 y=np.zeros(len(b));y[use]=res.eqlin.marginals
 for scale in (1,2,3,4,6,8,12,24,48,100,1000,10000,1000000):
  pr=np.rint(y*scale).astype(np.int64)
  if margin(pr,system)>0:return [int(x)for x in pr]
 raise ValueError('no integer price')

import hashlib,json,zlib,base64,pathlib
def key(l):return hashlib.sha256(bytes(np.asarray(l,dtype=np.uint8))).hexdigest()
def pack(y):return base64.b64encode(zlib.compress(np.array(y,dtype='<i4').tobytes(),9)).decode('ascii')
def unpack(k):return np.frombuffer(zlib.decompress(base64.b64decode(k)),dtype='<i4').astype(np.int64)
def run(mode,beg,end,only=None):
 pars,mn=orbits();reps=np.flatnonzero(mn==np.arange(len(mn)));assert len(reps)==1228 and len(mn)==46656
 hist=collections.Counter(); minimum=None;dout={};seen=set()
 if mode=='check':
  prices={}
  for f in sorted(pathlib.Path(__file__).parent.glob('prices-*.json')):
   for j,d0 in json.loads(f.read_text()).items():
    d=prices.setdefault(j,{});assert not (set(d)&set(d0));d.update(d0)

 for idx,j0 in enumerate(reps[beg:end],beg):
  j=int(j0)
  if only is not None and j not in only:continue
  hist['representatives']+=1;hist['labeled']+=int(np.sum(mn==j))
  info=getinfo(pars[j])
  if info is None:hist['core_overrun']+=1;continue
  A,v,t,x,b=info;ss=collections.Counter();loc={}
  def check(l):
   nonlocal minimum
   ss['occupancies']+=1
   if localclose(A,v,t,l)[0]:ss['bounds']+=1;return False
   sys0=edgepairs(A,v,l);k=key(l);assert (j,k) not in seen;seen.add((j,k))
   if mode=='find':
    y,steps=fastprice(sys0)
    if y is None:y=slowprice(sys0)
    if y is None:ss['open']+=1;return True
    loc[k]=pack(y)
   else:y=unpack(prices[str(j)][k])
   assert len(y)==72*28 and max(abs(int(w))for w in y)<100000000
   m=margin(y,sys0);assert m>0
   minimum=m if minimum is None else min(m,minimum);ss['strict']+=1
   return False
  nd,tot,rem,_=ipsearch(x,b,v,solution=check);ss['nodes']=nd
  assert tot==ss['occupancies'] and rem==ss['open']
  if rem:print('UNPROVED',j,rem,flush=True)
  if tot:hist['nonempty_cores']+=1
  if mode=='check':assert set(prices.get(str(j),{}))=={k for jj,k in seen if jj==j}
  if loc:dout[str(j)]=loc
  hist.update(ss)
 if mode=='find':print('PRICES '+json.dumps(dout,separators=(',',':')),flush=True)
 print('CHECK',beg,end,dict(hist),'min',minimum,flush=True)
 if mode=='check'and beg==0 and end==len(reps):
  assert hist['labeled']==46656 and hist['core_overrun']==560 and hist['nonempty_cores']==18 and hist['occupancies']==375 and hist['open']==0
  assert hist['bounds']==293 and hist['strict']==82 and minimum==25
  assert set(prices)=={str(j)for j,k in seen}
if __name__=='__main__':
 # Local row/column corollary, after exclusion of an admissible fourth representation.
 for es in it.product(range(4),repeat=4):
  a,b,c,d=es
  if max(a+b,c+d,a+c,b+d)>5 or es.count(0)>1:continue
  assert sum(q<=2 for q in es)>=2 and any(q in (1,2) for q in es)
 import argparse
 a=argparse.ArgumentParser();a.add_argument('--find',action='store_true');a.add_argument('--range',nargs=2,type=int,default=[0,1228]);a.add_argument('--only',nargs='+',type=int);z=a.parse_args()
 run('find' if z.find else 'check',*z.range,z.only)
