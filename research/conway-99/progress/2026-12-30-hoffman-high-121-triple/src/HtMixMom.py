from itertools import combinations
from functools import lru_cache
import numpy as np,sys,os,json
from scipy.sparse import coo_matrix,csr_matrix,vstack

def mask(s):return (int(s.split(':')[0],16)<<64)|int(s.split(':')[1],16)
def unpack(s):return np.array([(mask(s)>>j)&1 for j in range(99)],dtype=np.int8)
def read(q):
 a,b=q.split(' A ');k,*aux=a.split(' F ');ix,key=map(int,k.split())
 ll=b.split();L=np.array([unpack(w)for w in ll[::2]]);H=np.array([unpack(w)for w in ll[1::2]]);fs=[];items=[]
 for w in aux:
  charge,c,p,m=w.split();fs.append(unpack(p)-unpack(m));items.append((int(charge),int(c)))
 return ix,key//100,L,H,np.array(fs),items
@lru_cache(None)
def words(n):return (((np.arange(1<<n,dtype=np.int32)[:,None]>>np.arange(n))&1)).astype(np.int8)
def run(ix,n,L,H,fs,items,fr,cert=False,raw=False):
 f=fs[fr];assert items[fr][1]==-1;S=np.arange(n);K=np.flatnonzero(f[n:]<0)+n;I=np.r_[S,K];O=np.array([i for i in range(99)if i not in I]);V=L[I[:,None],I];assert (H[I[:,None],I]==V).all()
 d=len(I);aa,bb=np.triu_indices(d,1);C=np.r_[np.ones(3,int),np.zeros(96,int)];wlist=[];size=[]
 for v in O:
  # Partition required high negative-neighbors into fixed named neighbors on S and free choices among K.
  k=2-(-fs[fr,S].astype(int))@L[v,S];assert not f[v]  # equivalently 2 + sum_{S} f(s) A_vs.
  k-=int(L[v,K].sum());u=np.flatnonzero(L[v,K]!=H[v,K]);w=words(len(u))
  w=w[w.sum(1)==k];ws=np.tile(L[v,K],(len(w),1));ws[:,u]=w;vK=np.c_[np.tile(L[v,S],(len(w),1)),ws]
  # Actual common-neighbor and sign counts within I.
  ok=(vK@V.T<=2-vK).all(1);vK=vK[ok]
  if len(vK)==0:return ('empty',int(v))
  cands=[0] if fs[0,v]!=0 or fs[1,v]!=0 or any(L[v,:3]) else [0,1];wordsL=[]
  for c in cands:
   z=vK[(vK@C[I])<=(0 if c else 4)]
   if len(z):wordsL.append(np.c_[z,np.full(len(z),c,dtype=np.int8)])
  if not wordsL:return ('empty',int(v))
  vK=np.vstack(wordsL);wlist.append(vK);size.append(len(vK))
 a=np.vstack(wlist).astype(int);c=a[:,-1];a=a[:,:-1];vv=np.repeat(np.arange(len(O)),size);ln=len(a)
 ub=coo_matrix((np.ones(ln),(vv,np.arange(ln))),shape=(len(O),ln));cf=[u for u,(_,flag)in zip(fs,items)];charges=[q for q,_ in items]
 W=vstack([ub,*[csr_matrix(x.T) for x in [a,a[:,aa]*a[:,bb],*(a*u[O[vv],None]for u in cf),a*c[:,None],c[:,None]]]]).tocsr()
 b=np.concatenate([np.ones(len(O),int),14-V.sum(1),2-V[aa,bb]-(V@V.T)[aa,bb],*[-2*q-4*u[I]-V@u[I]for u,q in zip(cf,charges)],4-4*C[I]-V@C[I],[22-C[I].sum()]])
 if raw:return (W,b,I,O,vv,a,c,size)
