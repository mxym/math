import sys,json,itertools,numpy as np
from pathlib import Path as P
from scipy import sparse

bits=np.arange(26)
def prep(id):
 lines=P(f'e2class-{id}.in').read_text().splitlines();nr,split,B=map(int,lines[0].split());which=np.fromstring(lines[1],sep=' ',dtype=int)
 row=np.array([[int(t) for t in l.split()] for l in lines[2:]]);return split,B,which,row[:,0],row[:,1:13]
def matrix(id,g,pts,e):
 split,B,which,qty,F=prep(id);S=F[which];wf=F[:,4:8].sum(1)-F[:,:4].sum(1);W=wf[which]
 A=np.zeros((26,26),int);A[:14,:14]=(g[:14,None]>>bits[:14])&1;A[:14,14:]=(g[14:28,None]>>bits[:12])&1;A[14:,:14]=A[:14,14:].T;A[14:,14:]=(g[28:,None]>>bits[:12])&1;assert np.array_equal(A,A.T)
 u,k,m=pts.T;v=((k+(m<<14))[:,None]>>bits)&1;fc=F[u];w=wf[u]
 b=[];rows=[]
 def block(X,t):
  X=np.array(X);t=np.array(t).ravel();X=X.reshape((len(t),len(u)));rows.append(sparse.csr_matrix(X));b.extend(t)
 block(np.min(np.stack([u,np.full_like(u,split)]),axis=0)[None,:]==np.arange(split+1)[:,None],np.r_[qty[:split],B]);far=u>=split
 lf=fc[:,8:12]<0;block(np.stack([far&lf[:,j]for j in range(4)]),[10]*4)
 ia,ib=np.tril_indices(4,-1);block((far[:,None]&lf[:,ia]&lf[:,ib]).T,2-((ia+ib)%2))
 block(v.T,14-A.sum(1));ia,ib=np.tril_indices(26,-1);block((v[:,ia]*v[:,ib]).T,2-A[ia,ib]-(A@A)[ia,ib]);q=np.array([1]*4+[2]*4+[1]*4)
 for g0,t in zip(fc.T,(-4*S-2*q-A@S).T):block(v.T*g0,t)
 so=np.r_[np.zeros(14,int),W[14:]]
 U=(W+A@so-3*so)//2;u0=(w+v@so)//2
 block(v.T*u0,-4*U-4-A@U);block(np.stack([u0,u0*u0]),[-22-sum(U),130-14*e-U@U]);whole=qty.copy();whole[split:]=0;np.add.at(whole,which,1)
 block(fc.T*u0,(F.T@(wf*whole)-7*(S.T@so))//2-S.T@U)
 block(v.T*(w==-2),4+2*W+(A@so)//2-A@(W==-2).astype(int))
 # Sum of internal I-degrees across each side of a possible I--I component agrees.
 mother=(F[:,4:8]<0)@(1<<bits[:4]);wing=(F[:,:4]<0)@(1<<bits[:4]);Tg=np.zeros(len(F),int)
 for v0,g0 in [(1,1),(4,-1),(2,2),(8,-2)]:Tg[wing==v0]=g0
 for mask,g0 in [(3,3),(12,-3),(5,4),(10,-4),(6,5),(9,-5)]:Tg[(wing==0)&(mother==mask)]=g0
 Tg[wf!=-2]=0;di=(v@so)//2;D0=4+2*W+A@so//2
 for j in range(1,6):
  c=(Tg==j).astype(int)-(Tg==-j).astype(int);block(c[u]*di,-c[which]@D0)
 # T signed and both short H/J inventories. Forms on the two five sets are exact.
 t=F[:,[0,2,4,6]].sum(1)-F[:,[1,3,5,7]].sum(1)
 for mk,sg in [(117,-1),(906,1)]:
  L=((mk>>bits)&1);oH=3*L-A@L+sg*t[which];h=-v@L+sg*t[u];assert max(h)<=0
  block(np.stack([h,h*h]),[-55-oH.sum(),67-oH@oH]);block(v.T*h,-10-4*oH-A@oH)
  # Known (+1) sites have degree14 exact. This is already in local H eigen relations.
 for rep in [((117>>bits)&1)-((906>>bits)&1)]:
  # V=3T-D_L+D_R ; covers the same short transfer; no extra station is assumed.
  R=3*t[which]-3*rep+A@rep;r=3*t[u]+v@rep
  block(v.T*r,-4*R-A@R)
 h=np.minimum(np.maximum(1,2-np.minimum(2,v.sum(1)-2)),73)
 h=np.minimum(np.where(v.sum(1)>=3,1,np.where(v.sum(1)==2,2,73)), np.where(u<split,qty[u],B))
 # remove all-zero rows and normalize exact sparse matrix
 X=sparse.vstack(rows,format='csr');b=np.array(b);have=(X.indptr[1:]>X.indptr[:-1]);assert np.all(b[~have]==0)
 return X[have],b[have],h
