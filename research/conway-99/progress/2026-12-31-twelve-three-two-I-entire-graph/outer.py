from pathlib import Path as P
import numpy as np,itertools as it,collections,json,sys
from scipy.sparse import csc_matrix


def model(B,frame,eps):
 F=np.array(list(B));n=np.array(list(B.values()));q=np.r_[[1]*4,[2]*4];W=F[:,4:].sum(1)-F[:,:4].sum(1);es,U,rows=frame;U=np.array(U);K=np.zeros((19,19),int);K[15,16]=K[16,15]=K[17,18]=K[18,17]=1
 V0=np.r_[[0]*15,[-1]*4];de=K.sum(1)
 ty=[(0,int(r))if i<15 else (1,int(r),int(U[15+(i-15^1)]))for i,r in enumerate(U)];uniq=sorted(set(ty));cd=np.array([uniq.index(x)for x in ty]);iu=np.eye(len(uniq),dtype=int)[cd]
 ps=sorted(set((min(cd[a],cd[b]),max(cd[a],cd[b]),int(K[a,b]))for a,b in it.combinations(range(19),2)));sp=np.zeros((19,19,len(ps)),int)
 for a,b in it.combinations(range(19),2):sp[a,b,ps.index((min(cd[a],cd[b]),max(cd[a],cd[b]),int(K[a,b])))]=1
 dem0=np.r_[F[U].T@V0, np.sum(V0==1),np.sum(V0==-2),V0@V0]
 targetF=(3*(F.T@n)+3*(F.T@(W*n))+7*F[U].sum(0)+2*19*q)
 target0=np.r_[targetF, int(eps==1),int(eps==2),46]-dem0
 # all I rows are known; prescribed exterior-neighbor feature totals by their exact vertices:
 sig=np.c_[np.ones(19,int),F[U],V0,np.zeros((19,2),int),de]
 nei=np.c_[14-de, -4*F[U]-2*q-K@F[U], -4*V0-8-K@V0, np.where(de==1,2,0), np.where(de==1,0,0), 12+38-de-K@de]
 # h on iso unknown; use difference between P and M. active: actual 2 P and 0 M.
 omit=np.array([u[0]==0 for u in uniq]);nei=iu.T@nei
 R=[('n',i)for i in range(len(n))if W[i]!=-2];rmap={v:i for i,(_,v)in enumerate(R)};m0=len(R);nt=len(uniq)
 targets=np.r_[[n[i]for _,i in R],target0,nei.ravel(),[sum(2-K[a,b] for a,b in it.combinations(range(19),2)if sp[a,b,k])for k in range(len(ps))]]
 cs=[];hi=[]
 for i,rr in enumerate(rows):
  if not rr:continue
  if W[i]==1:rr=[m for m in rr if m.bit_count()in ((5,6)if eps==1 else(6,))]
  if W[i]==-1:rr=[m for m in rr if m.bit_count()in ((1,)if eps==1 else(1,2))]
  if not rr:return None
  Z=((np.array(rr)[:,None]>>np.arange(19))&1);d=Z.sum(1);s=3+3*W[i]-d;u=Z@iu
  l=len(rr);cy=np.zeros((l,len(targets)),int);cy[:,rmap[i]]=1
  cy[:,m0:m0+11]=np.c_[s[:,None]*F[i],s==1,s==-2,s*s]
  offset=m0+11
  feat=np.c_[np.ones(l,int),np.tile(F[i],(l,1)),s,np.full(l,int(W[i]==1)),np.full(l,int(W[i]==-1)),d];C=u[:,:,None]*feat[:,None,:]
  C[:,omit,10]-=C[:,omit,11];C[:,omit,11]=0
  cy[:,offset:offset+nt*13]=C.reshape(l,nt*13)
  for k in range(len(ps)):
   a,b=np.where(sp[:,:,k]);cy[:,offset+nt*13+k]=(Z[:,a]*Z[:,b]).sum(1)
  cy=np.unique(cy,axis=0);cs.append(cy);hi.extend([int(n[i])]*len(cy))
 return csc_matrix(np.concatenate(cs).T),targets,np.array(hi)
