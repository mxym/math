"""Requires Python 3 and NumPy; reads all permutation orbit representatives from stdin.
Output rows REPORT contain both fixed-pi marked counts and stabilizer orbits.
No cutoffs or tolerances; optional arguments: start_index stop_index.
"""
import numpy as np,sys,json
from collections import Counter
from itertools import combinations
def mat_rank(A):
 A=A.copy()%7;n,d=A.shape;I=[];r=0
 for j in range(d):
  opt=np.flatnonzero(A[r:,j])
  if not len(opt):continue
  k=r+int(opt[0]);A[[k,r]]=A[[r,k]];A[r]=A[r]*pow(int(A[r,j]),-1,7)%7
  for i in range(n):
   if i!=r and A[i,j]:A[i]=(A[i]-A[i,j]*A[r])%7
  I.append(j);r+=1
  if r==n:break
 return A,I
def kin(A):
 R,pi=mat_rank(A);F=sorted(set(range(A.shape[1]))-set(pi));B=np.zeros((A.shape[1],len(F)),int)
 for i,j in enumerate(F):B[j,i]=1
 for i,p in enumerate(pi):B[p]=-R[i,F]%7
 assert not np.any(A@B%7);return B
def inv(A):
 n=A.shape[0];R,pi=mat_rank(np.c_[A,np.eye(n,dtype=int)]);assert pi==list(range(n));return R[:,n:]
def batrank(R):
 A=R.copy()%7;n,d,_=A.shape;rank=np.zeros(n,int);det=np.ones(n,int);idx=np.arange(n);iv=np.array([0,1,4,5,2,3,6],int)
 for k in range(d):
  diag=np.diagonal(A[:,k:,k:],axis1=1,axis2=2);sel=np.any(diag,axis=1);p=k+np.argmax(diag!=0,axis=1)
  nz=np.any(A[:,k:,k:]!=0,axis=(1,2))
  # At a zero diagonal remainder, add one off-diagonal coordinate to another by congruence.
  hard=np.flatnonzero((~sel)&nz)
  if len(hard):
   m=d-k;where=np.argmax((A[hard,k:,k:]!=0).reshape(len(hard),-1),axis=1);u=k+where//m;v=k+where%m
   A[hard,u,:]=(A[hard,u,:]+A[hard,v,:])%7
   A[hard,:,u]=(A[hard,:,u]+A[hard,:,v])%7
   p[hard]=u
  t=A[idx,k,:].copy();A[idx,k,:]=A[idx,p,:];A[idx,p,:]=t
  t=A[idx,:,k].copy();A[idx,:,k]=A[idx,:,p];A[idx,:,p]=t
  z=A[:,k,k].copy();assert np.array_equal(z!=0,nz)
  det=det*np.where(nz,z,1)%7;rank+=nz
  if k+1<d:A[:,k+1:,k+1:]=(A[:,k+1:,k+1:]-A[:,k+1:,k,None]*A[:,None,k,k+1:]*iv[z,None,None])%7
 return rank,det
def match(L):
 if not L:yield ();return
 v=L[0]
 for j in range(1,len(L)):
  for g in match(L[1:j]+L[j+1:]):yield ((v,L[j]),)+g
def ppgrp(pi):
 from itertools import product,permutations
 P=[1,0,3,2];Q=[3,2,1,0];loc=[p for p in permutations(range(4)) if all(p[P[i]]==P[p[i]] and p[Q[i]]==Q[p[i]] for i in range(4))]
 gs=[]
 for pr in permutations(range(3)):
  for ls in product(loc,repeat=3):
   s=tuple(4*pr[b]+ls[b][t] for b in range(3) for t in range(4))
   if all(s[pi[i]]==pi[s[i]] for i in range(12)):gs.append(s)
 return gs
def adj(pi,h):
 t=39;n=12;A=np.zeros((t,t),int);P=np.array([1,0,3,2,5,4,7,6,9,8,11,10]);Q=np.array([3,2,1,0,7,6,5,4,11,10,9,8])
 for i,j in combinations(range(3),2):A[i,j]=A[j,i]=1
 for i in range(12):
  for k,l in [(0,3+i),(1,15+i),(2,27+i),(3+i,15+i),(3+i,27+i),(3+i,3+P[i]),(15+i,15+Q[i]),(27+i,15+pi[i]),(27+i,27+h[i])]:A[k,l]=A[l,k]=1
 return A
from itertools import product
PP=json.load(sys.stdin)
assert len(PP)==49 and sum(w for p,w in PP)==3712

def allmatch12():
 out=[]
 for mm in match(tuple(range(12))):
  a=[0]*12
  for u,v in mm:a[u]=v;a[v]=u
  out.append(a)
 return np.array(out)
def cubicsig(fixed,h):
 V=36;E=fixed+[(24+i,24+j) for i,j in enumerate(h) if i<j]
 par=list(range(V));t=[[]for i in range(V)];xor=[0]*V;sig=[];cnt=0
 def root(i):
  while par[i]!=i:par[i]=par[par[i]];i=par[i]
  return i
 for a,b in E:
  pa,pb=root(a),root(b)
  if pa!=pb:par[pa]=pb;t[a].append(b);t[b].append(a)
  else:
   v=1<<cnt;cnt+=1;xor[a]^=v;xor[b]^=v;sig.append(v)
 def walk(a,p):
  v=xor[a]
  for b in t[a]:
   if b!=p:
    w=walk(b,a);sig.append(w);v^=w
  return v
 c=0
 for i in range(V):
  if par[i]==i:
   assert walk(i,-1)==0;c+=1
 return c,0 not in sig and len(set(sig))==len(sig)
def scanX(j,pi,weight,HH,HHL):
 import time
 I=np.arange(12);A=adj(pi,HH[0]);A[27:,27:]=0
 U=3*np.eye(39,dtype=int)-A+4;R,p=mat_rank(U[:27,:27]);J=U[np.ix_(p,p)];iv=inv(J)
 d0=int(batrank(J[None])[1][0])
 S=U-U[:,p]@iv@U[p,:];Z=kin(S[:27,27:]);k=12-Z.shape[1]
 hard=6-k # old-invisible independent paired-wing harmonic directions
 fixed=[(a,b)for a,b in combinations(range(36),2)if A[3+a,3+b]]
 T=S[27:,27:];H=HH
 # Exact physical-neighbour cap in the three cross blocks
 P=np.array([1,0,3,2,5,4,7,6,9,8,11,10]);Q=np.array([3,2,1,0,7,6,5,4,11,10,9,8]);pi=np.array(pi)
 valid=np.ones(len(H),bool)
 for i,b in product(range(12),repeat=2):
  if int(i==b)+int(P[i]==b)+int(Q[i]==b)+int(pi[i]==b)>2:valid[:]=False
  valid &= int(i==b)+int(P[i]==b)+(H[:,b]==i).astype(int)+int(i==pi[b])<=2
  valid &= int(i==pi[b])+int(Q[i]==pi[b])+(pi[H[:,b]]==i).astype(int)+int(i==b)<=2
 C=np.matmul(Z.T,np.matmul(T[None,:,:]-HHL,Z))%7
 r,d=batrank(C);r=r+len(p)+2*k;d=d*d0*((-1)**k)%7
 is_sq=np.isin(d,[1,2,4]);pas=(r+2*hard<38)|((r+2*hard==38)&(is_sq==(hard%2==0)))
 for a in range(0,len(H),1131):
  b=A.copy();b[27+I,27+H[a]]=1;q,det=batrank((3*np.eye(39,dtype=int)-b+4)[None]);assert q[0]==r[a] and (det[0]in (1,2,4))==is_sq[a]
 gs=ppgrp(pi);idxmap={tuple(h):i for i,h in enumerate(H)};orbkeep=np.ones(len(H),bool)
 for g in gs:
  g=np.array(g);gi=np.argsort(g);temp=g[H[:,gi]]
  orbkeep &= np.arange(len(H))<=np.array([idxmap[tuple(h)] for h in temp])
 shapes=Counter();example={};orbs=Counter()
 for a in np.flatnonzero(valid):
  c,okay=cubicsig(fixed,H[a].tolist())
  key=(c,okay,int(r[a]),bool(is_sq[a]),bool(pas[a]));shapes[key]+=1
  if orbkeep[a]:orbs[key]+=1
  if c==1 and okay and not pas[a] and key not in example:example[key]=(int(a),H[a].tolist())
 def brief(o):
  return dict(physical=sum(o.values()),three_edge=sum(n for (c,k,r,s,p),n in o.items() if k),rejected=sum(n for (c,k,r,s,p),n in o.items() if k and not p),connected_before=sum(n for (c,k,r,s,p),n in o.items() if k and c==1),connected_rejected=sum(n for (c,k,r,s,p),n in o.items() if k and c==1 and not p))
 print('REPORT',json.dumps(dict(id=j,pi=pi.tolist(),pi_orbit=weight,third_rank=k,per_pi=brief(shapes),rooted_orbits=brief(orbs))),flush=True)
if __name__=='__main__':
 H=allmatch12();I=np.arange(12);HL=np.zeros((len(H),12,12),int);HL[np.arange(len(H))[:,None],I[None,:],H]=1
 for j in range(*(map(int,sys.argv[1:]) if len(sys.argv)>1 else (0,len(PP)))):
  p,w=PP[j];scanX(j,p,w,H,HL)
