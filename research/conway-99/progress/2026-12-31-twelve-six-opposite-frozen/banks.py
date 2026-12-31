import cores
from exact import witness
from general import general,groupgeneral
import numpy as np
from scipy.sparse import vstack,csr_matrix,coo_matrix
from functools import lru_cache
from pathlib import Path
qs=np.r_[np.ones(4,int),np.full(4,2),np.ones(4,int)];QS=np.r_[qs,np.ones(10,int)];sk=[0,1,2,3,8,9,10,11]
@lru_cache(maxsize=8192)
def frame(i,c,j):
 cc=cores.cc;f,n,_,E,ri,fq,w,N,NI,os,cls=cc.united(i,c)[0];wrs=N[4:];fr=fq[wrs];mate=cls[j][4:]-4;acl=np.eye(10,dtype=int)[mate]
 H=np.block([[cores.ctx[i],7*fr.T+2*qs[:,None]],[7*fr+2*qs[None,:],21*np.eye(10,dtype=int)+2-7*acl]])
 gg=np.block([[f[:8,sk],fr[:,sk].T],[fr[:,sk],3*np.eye(10,dtype=int)-acl]]);assert np.array_equal(H,H.T)and np.array_equal(gg,gg.T)
 return wrs,9*H-11*np.outer(QS,QS),44*np.eye(18,dtype=int)+11*(gg<0).astype(int)-2
def pruned(X,b,l,h):
 up=h-l;b=b-X@l;sel=up>0
 if not np.any(sel):return (None if np.any(b!=0)else (X[:,sel],b,up[sel]))
 return X[:,sel].tocsr(),b,up[sel]
def single(i,c,j):
 cc=cores.cc;z,nB=cc.united(i,c);f,n,_,E,ri,fq,w,N,NI,os,cls=z;mt=cls[j];X,b,e,h,(ka,pa,pairs)=cc.lab(z,c,mt);nm=16 if nB>=41 else 15;kk=len(n)-nm;ix=np.arange(len(b));keep=(ix<84+kk)|(ix>=84+len(n));X=X[keep];b=b[keep]
 B0=ka>=kk;leaf=f[ka,8:]<0;ll=np.vstack([B0,*[B0&leaf[:,j]for j in range(4)],*[B0&leaf[:,i]&leaf[:,j]for i in range(4)for j in range(i)]]);X=vstack((X,csr_matrix(ll)),format='csr');b=np.r_[b,nB,[10]*4,[2-(i+j)%2 for i in range(4)for j in range(i)]]
 near=np.eye(14,dtype=int)[pairs[pa]].sum(axis=1)[:,4:];tip,H,G=frame(i,c,j);vf=np.c_[f[ka][:,sk],-near];ok=witness(H,63*np.c_[f[ka],-near]+7*QS,196)&witness(G,11*(vf<0)-2+44*(vf==3),42)
 h[~ok]=0;R=cc.propagate(X,b,np.ones(len(b),bool),h)
 if isinstance(R,str):
  assert R.split()[0]=='EMPTY';return None
 return pruned(X,b,*R)
def two(i,c,a,b):
 return side(i,c,a,c+2,b)
def side(i,c,a,d,b):
 cc=cores.cc;r=general(i,c,a,d,b)
 if len(r)==3:
  assert r[0]=='empty';return None
 X,t,e,h,dt=r;D,mm,rs,V,NAM,ri,phys,rids=dt;ix={int(u):k for k,u in enumerate(NAM)};F=cores.core(i)[0][rs];ok=np.ones(len(h),bool)
 for side,j in ((c,a),(d,b)):
  tips,H,G=frame(i,side,j);iki=np.array([ix[u]for u in tips]);v=-V[:,iki]+3*(D[:,None]==iki[None,:]);vf=np.c_[F[:,sk],v];ok&=witness(H,63*np.c_[F,v]+7*QS,196)&witness(G,11*(vf<0)-2+44*(vf==3),42)
 h[~ok]=0;ineq=cc.propagate(X,t,e,h)
 if isinstance(ineq,str):assert ineq.split()[0]=='EMPTY';return None
 lo,hi=ineq;orb,n=groupgeneral(i,c,a,d,b,dt);T=coo_matrix((np.ones(len(h),int),(np.arange(len(h)),orb)),shape=(len(h),n)).tocsr();X=X@T;lb=np.zeros(n,int);hb=np.full(n,100,int);np.maximum.at(lb,orb,lo);np.minimum.at(hb,orb,hi)
 if np.any(lb>hb):return None
 return pruned(X,t,lb,hb)
