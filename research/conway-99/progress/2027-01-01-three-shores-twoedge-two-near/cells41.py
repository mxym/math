import numpy as np,sys
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import maximum_bipartite_matching as bpm
from collections import Counter
from itertools import combinations

def bits(m):return [i for i in range(int(m).bit_length()) if int(m)>>i&1]
def make(raw):
 A,V,bitsv,B,C,wr=raw;bf=np.zeros(35,dtype=np.int16);bf[[23,24,25]]=1
 OM=2+12*np.eye(35,dtype=int)-A-A@A;res=2-V-V@A;N=1<<np.arange(35);tr=np.array(list(range(23))+list(range(28,35))+list(range(23,28))+list(range(35,41)));key={int(x):c for x,c in zip(bitsv,C)}
 U=((np.arange(64)[:,None]>>np.arange(6))&1).astype(np.int16);U0=U[U.sum(1)<=2]
 rg=bitsv&((1<<21)-1);near=[7*i+j for i in range(3) for j in (1,2,3,4)];cent=[0,7,14];ds=[21,22,30,31,32,33,34];dt=V[:,ds].sum(1);bc=np.where(B,dt,1+dt+V[:,cent].sum(1));z=np.where(B,dt-2,2+dt-V[:,near].sum(1)-2*V[:,cent].sum(1));cl=bitsv&(A[22]@N) 
 def chk(row,ret=False):
  w=np.array(row,dtype=np.int64);T=((w[:,None]>>np.arange(41))&1)[np.ix_(tr,tr)].astype(np.int16)
  W=T[35:,:35];S=T[35:,35:];M=2+12*np.eye(41,dtype=int)-T-T@T
  nx=(W@N);cs=C[np.searchsorted(np.sort(bitsv),nx)] if False else np.array([key[int(x)] for x in nx])
  live0=(V[:,22]==0)&~np.isin(C,cs)
  for i,j in zip(*np.where(np.triu((M[:35,:35]==0)&(OM>0),k=1))):live0&=V[:,i]*V[:,j]==0
  zb=W[:,ds].sum(1);bb=W[:,:21].sum(axis=1)==0;zw=np.where(bb,zb-2,2+zb-W[:,near].sum(1)-2*W[:,cent].sum(1))
  live0&=(B|(rg!=0)) & ((V@bf)<=bc)
  for b in (-1,1):
   p=np.maximum(b*zw-1,0);q=np.maximum(b*wr-1,0);ifail=np.sum(p)+np.sum(q)>2 or p@S@p+2*p@W@q+q@A@q!=0
   if ifail:return 'field0'
   ex=np.maximum(b*z-1,0);live0&=(ex<=2-p.sum()-q.sum())&((ex==0)|((V@q)==0))
  dz=np.r_[wr,zw]
  if np.any((dz*dz).sum()>37):return 'field2'
  # remaining exact neighborhoods and complements for every named vertex, using actual total mass, squared norm.
  from m35 import check
  if not check(dz,0,37,T):return 'field1'
  i0=np.flatnonzero(live0);vv=V[i0];r0=res[i0];q=bitsv[i0];nu=2-vv@T[22,:35];vwt=vv@W.T
  qhole=(M[35:,:35]==0).astype(np.int16)@N; rc=vv@W.T+0 
  sco=[];s1=[];s2=[];tags=[];nfull=0
  for u in U0:
   if any(u[j]*u[h] and M[35+j,35+h]<=0 for j,h in combinations(range(6),2)):continue
   mask=(nu==u.sum())
   ub=u@W;mask&=np.all(r0>=ub,axis=1);mask&=(vwt+u+u@S<=2).all(axis=1)
   den=0
   for j in np.flatnonzero(u):den|=int(qhole[j])
   mask&=(q&den)==0
   mask&=(V[i0]@bf+int(u@bb)<=bc[i0])
   for b in (-1,1):
    if u@np.maximum(b*zw-1,0)>0:mask&=b*z[i0]<=1
   ii=np.flatnonzero(mask);idx=i0[ii]
   if not len(ii):continue
   rr=cl[idx]|(int(u@(1<<np.arange(6)))<<35);nfull+=len(ii)
   s1.extend(C[idx]);s2.extend(rr);tags.extend(idx);sco.extend([int(u@(1<<np.arange(6)))]*len(ii))
  if len(set(s1))<58 or len(set(s2))<58:return 'cells'
  a,b=np.unique(s1,return_inverse=True)[1],np.unique(s2,return_inverse=True)[1]
  assert len(set(a))==len(set(b))==58
  def full(a,b):return (len(a)>=58 and sum(bpm(coo_matrix((np.ones(len(a)),(a,b)),shape=(58,58)).tocsr(),perm_type='column')>=0)==58)
  if not full(a,b):return 'coupling'
  iv=np.array(tags,dtype=int);v=np.column_stack([V[iv],U[np.array(sco)]]).astype(np.int64)
  return v,a,b,T,iv
 return chk

def perfect(a,b):
 if len(a)<58:return False
 h=coo_matrix((np.ones(len(a)),(a,b)),shape=(58,58)).tocsr();return sum(bpm(h,perm_type='column')>=0)==58
