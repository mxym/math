import itertools, numpy as np
from scipy.sparse import csr_matrix,vstack
from functools import lru_cache
import cores
from functools import lru_cache
Q=np.array([1]*4+[2]*4+[1]*4);
def united(*arg):return cores.cc.united(*arg)
def general(j,c,ia,c2,ib):
 Z,nB=united(j,c);ZZ,_=united(j,c2)
 f,n,g,E,ri,fq,w,U,UI,os,cls=Z;V=ZZ[7];A=cls[ia];B=ZZ[-1][ib];nmasks=16 if nB>=41 else 15;k0=len(n)-nmasks;dim=len(n);K=12;fx=np.array([0,1,2,3,8,9,10,11]);hidx=np.array([0,1,2,3,8,9,10,11])
 roots=[c,c2];NE=[U,V];MT=[A,B];NAM=np.sort(np.unique(np.r_[np.arange(8),U,V]));ix={int(u):i for i,u in enumerate(NAM)};nn=len(NAM);assert nn==28;off0=4
 typed=np.c_[np.ones(dim,int),-f];targets=np.c_[np.full(dim,14),4*f+2*Q];actual=len(ri);env=np.ones(actual,bool);env[NAM]=False;capext=n.copy()
 for phys in NAM:capext[ri[phys]]-=1
 # The artificially expanded last block of up to fifteen mask classes has free counts. Use a safe sitewise upper cap and a fixed true total separately.
 capext[k0:]=[nB if i==0 else 10 if i.bit_count()==1 else 2 if i.bit_count()==2 else 1 for i in range(nmasks)];assert all(capext>=0)
 extids=np.flatnonzero(capext>0)
 # Individual interval tests in each signed difference/sum of two of the 13 known features. Weaken all mandatory edges to upper capacities for these quick bounds.
 H0=np.eye(13,dtype=int);H=np.array([*H0,*[H0[i]+t*H0[k]for i in range(13)for k in range(i)for t in (-1,1)]])
 @lru_cache(None)
 def interval(r):
  cnt=capext[(E[r]&2)!=0].copy();cols=np.flatnonzero(E[r]&2); 
  if capext[r] and r>=k0:pass
  p=np.sort(np.repeat(typed[cols]@H.T,cnt,axis=0),axis=0);z=np.zeros((1,H.shape[0]),dtype=int)
  return np.r_[z,np.cumsum(p[:14],axis=0)],np.r_[z,np.cumsum(p[::-1][:14],axis=0)]
 groups=[];rids=[];phys=[];nnms=[];links={};subc=[];lo=0
 def toglobal(M,nei):return np.array([sum(1<<ix[v] for k,v in enumerate(nei) if int(t)>>k&1)for t in M],dtype=np.int64)
 pmats=[]
 for theta in range(2):
  ne=NE[theta];mt=MT[theta];pairs=[(1<<a)|(1<<b)for a in range(14)for b in range(a)if b!=mt[a]];pmats.append(np.array(pairs,int));assert len(pairs)==84
 for u in list(NAM)+[-1-r for r in extids]:
  r=ri[u] if u>=0 else -1-u; dest=len(groups);groups.append(1 if u>=0 else capext[r]);rids.append(r);phys.append(u);bs=[]
  for d in range(2):
   ne=NE[d];mt=MT[d];nm=ri[ne]
   if u==roots[d]:dv=np.array([16383])
   elif u in ne:dv=np.array([1<<int(mt[np.flatnonzero(ne==u)[0]])])
   else:dv=pmats[d]
   raw=(dv[:,None]>>np.arange(14))&1;base=np.ones(len(dv),bool)
   for h,v in enumerate(ne):
    if u==v:continue
    if v<8:base&=(raw[:,h]==int(f[r,fx[v]]==-1))
    if 0<=u<8:base&=(raw[:,h]==int(fq[v,fx[u]]==-1))
    base&=((E[r,nm[h]]&(1<<raw[:,h]))!=0)
   bs.append(toglobal(dv[base],ne))
  common=sum(1<<ix[k] for k in set(U)&set(V)); mult=bs[0][:,None]|bs[1][None,:];ok=(bs[0][:,None]&common)==(bs[1][None,:]&common);add=(int(f[r,c]==-1)<<ix[c]) | (int(f[r,c2]==-1)<<ix[c2]);missing=set(range(8))-set(U)-set(V)-{c,c2};add|=sum((int(f[r,hidx[v]]==-1)<<ix[v]) for v in missing);mm=mult[ok]|add;near=(mm[:,None]>>np.arange(nn))&1
  if u>=0 and len(mm):assert not np.any(near[:,ix[u]])
  # Corners/leaf edges for all physical stations must coincide exactly with known eigenfield coordinates.
  if len(mm):
   st=near[:,:8];fixed=(f[r,hidx]==-1).astype(int);mask=(st==fixed[None,:]).all(1);near=near[mask];mm=mm[mask]
  if len(mm):
   rem=targets[r] - near@typed[ri[NAM]];d0=rem[:,0];l,h=interval(r);mask=(d0>=0)&(d0<len(l));near=near[mask];mm=mm[mask];dd=d0[mask];res=rem[mask]@H.T;mask=(res>=l[dd]).all(1)&(res<=h[dd]).all(1);near=near[mask];mm=mm[mask]
  if not len(mm)and(r<k0 or u>=0):return ('empty',u,r)
  nnms.extend(mm.tolist());subc+= [dest]*len(mm)
 # sparse feature layout
 d=np.array(subc,int);mm=np.array(nnms,int);v=((mm[:,None]>>np.arange(nn))&1).astype(int);gr=len(groups);r=np.array(rids)[d];Xrows=[];bs=[];qs=[]
 def row(y,b,eq=True):
  if not np.any(y) and b==0:return
  Xrows.append(csr_matrix(y[None,:]));bs.append(b);qs.append(eq)
 Bgrp=np.array(rids)>=k0
 for h in range(gr):
  if not Bgrp[h]:row(d==h,groups[h])
 maskB=r>=k0;leaf=(f[r,8:]==-1)
 row(maskB,nB)
 for i in range(4):
  row(maskB&leaf[:,i],10)
  for k in range(i):row(maskB&leaf[:,i]&leaf[:,k],2-(i+k)%2)
 for i,u in enumerate(NAM):
  for t in range(13):row(v[:,i]*typed[r,t],targets[ri[u],t])
  for k in range(i):
   row((d==i)*v[:,k]-(d==k)*v[:,i],0);row(v[:,i]*v[:,k]+(d==i)*v[:,k],2)
 # proposal at least includes mandatory named neighbor pair among neighborhood; further triangles in latest subdivision.
 X=vstack(Xrows,format='csr');hi=np.array(groups)[d];return X,np.array(bs),np.array(qs,bool),hi,(d,mm,r,v,NAM,ri,phys,rids)
def groupgeneral(z,c,ia,c2,ib,data):
 d,mm,r,v,NAM,ri,phys,rids=data; n=len(d);G=[];ix={int(u):i for i,u in enumerate(NAM)};off=[]
 for th,ind in ((c,ia),(c2,ib)):
  Z,_=united(z,th); near,mt=Z[7][4:],Z[-1][ind][4:]-4;ls={}
  for i,k in enumerate(mt):
   if i>=k:continue
   u,u2=ix[near[i]],ix[near[k]];a,b=ri[near[i]],ri[near[k]];
   if a>b:a,b=b,a;u,u2=u2,u
   if a==b:G.append([(u,u2)])
   ls.setdefault((a,b),[]).append((u,u2))
  for vals in ls.values():
   for (u,v1),(w,v2)in zip(vals[1:],vals):G.append([(u,w),(v1,v2)])
 acc=np.arange(n);keys={(int(h),int(t)):i for i,(h,t)in enumerate(zip(d,mm))};assert len(keys)==n
 def rep(i):
  while acc[i]!=i:acc[i]=acc[acc[i]];i=acc[i]
  return i
 for p in G:
  m=mm.copy();cc=d.copy()
  for a,b in p:
   x=((mm>>a)^(mm>>b))&1;m^=(x<<a)|(x<<b);cc[d==a]=b;cc[d==b]=a
  lookup=np.fromiter((keys.get((int(v),int(z)),-1)for v,z in zip(cc,m)),int)
  assert np.min(lookup)>=0,p
  for i,t in enumerate(lookup):acc[rep(i)]=rep(t)
 ix,vec=np.unique([rep(i)for i in range(n)],return_inverse=True);return vec,len(ix)
