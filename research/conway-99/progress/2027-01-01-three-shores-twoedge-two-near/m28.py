from gframes import *

from scipy.sparse import csr_matrix,vstack,eye,hstack

from collections import Counter
import sys
def raw():
 S=[];ism=[];nt=[]
 for a,b,c in product(range(7),repeat=3):
  if (a,b,c).count(0)>1:continue
  for t in range(1<<7):
   if t.bit_count()>3:continue
   S.append((1<<a)|(1<<(7+b))|(1<<(14+c))|(t<<21));ism.append(0);nt.append(t.bit_count())
 for t in range(1<<7):
  if t.bit_count()<=4:S.append(t<<21);ism.append(1);nt.append(t.bit_count())
 V=np.array([[(x>>i)&1 for i in range(28)] for x in S],dtype=np.int8);return V,np.array(ism),np.array(nt)
V,ism,nt=raw()
def get(f):
 K=graph(f);M=2+12*np.eye(28,dtype=int)-K-K@K;dd=K[21:,21:].sum(axis=1);e=dd.sum()//2;bdg=9-3*e-sum(dd*(dd-1)//2)
 slack=(nt*(nt-1)//2)*(1-ism)+(nt-1)*(nt-2)//2*ism
 keep=slack<=bdg;v=V[keep];bb=ism[keep];rr=2-v-v@K
 mask=np.min(rr,axis=1)>=0
 for i,j in combinations(range(28),2):
  if M[i,j]==0:mask&=(v[:,i]&v[:,j])==0
  if M[i,j]<0:raise ValueError
 v=v[mask];bb=bb[mask];ss=(~bb.astype(bool));rr=rr[mask]
 # 2*d_D <= near_hits holds only on D, and B degree equality implies blind cannot have >7 etc, enforced small inequality
 sidx=np.flatnonzero(ss);bidx=np.flatnonzero(bb)
 # exact two-step budget, degree included; 11 blind and D-B fixed
 pi,pj=np.triu_indices(28);active=M[pi,pj]>0
 pi=pi[active];pj=pj[active]
 A=vstack([csr_matrix((v[:,pi]*v[:,pj]).T),csr_matrix(bb[None,:]),csr_matrix(v[:,21:].T*bb)]).tocsr()
 b=np.r_[M[pi,pj],11,2+dd];u=np.ones(len(v),dtype=int)
 # Blind of tag size 0/1/2 can repeat up to 11, degree to tagged D, and pair margin, respectively; sparse triple cannot repeat.
 for i in bidx:
  L=np.flatnonzero(v[i]);u[i]=min([11]+[int(2+dd[k-21]) for k in L]+[int(M[x,y]) for x,y in combinations(L,2)]+([1] if len(L)>2 else []))
 # Every distinct pair of singles with same root triple would have ≥3 common neighbors
 z=v[sidx,:21]@np.array([1<<i for i in range(21)],dtype=int);keys,k=np.unique(z,return_inverse=True);C=csr_matrix((np.ones(len(k),dtype=int),(k,sidx)),shape=(len(keys),len(v)))
 A=vstack([hstack([A,csr_matrix((A.shape[0],len(keys)),dtype=int)]),hstack([C,eye(len(keys),format='csr',dtype=int)])]).tocsr()
 b=np.r_[b,np.ones(len(keys),dtype=int)];u=np.r_[u,np.ones(len(keys),dtype=int)]
 return A,b,u
