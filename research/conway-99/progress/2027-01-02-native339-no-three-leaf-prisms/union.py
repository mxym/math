from rim import *

import numpy as np
from pathlib import Path
import json,sys
def mat(i,board,subset=0,labels=False):
 p,bb,ep,ool=board;n=21
 R,e,D,Y,C,a,b,pp,dom=run0(i);assert p==pp
 core=np.array([[m>>j&1 for j in range(n)] for m in bb]);Y0=np.array(Y+[C(m&63)for m in bb[18:21]]).T
 tri=[1<<i|3<<(6+2*i) for i in range(6)];zz=core
 z=np.array([[m>>j&1 for j in range(n)] for q,m in ool])
 q=np.array([q for q,m in ool]);co=np.array([C(int(r))for r in q]).T
 namedG=np.array([j>=18 or (m>>18).bit_count()==2 for j,m in enumerate(bb)],dtype=int)
 extG=np.array([(m>>18).bit_count()==2 for r,m in ool],dtype=int)
 ok=np.all(z@(np.eye(n,dtype=int)*1) <=1,axis=1)
 ok&=(z@namedG<=1+3*extG)
 refG=np.ones(n,dtype=int)+3*namedG-zz@namedG
 if min(refG)<0:return
 Aj=np.column_stack([np.eye(n,dtype=int)[:,h] for h in range(n)])*3-zz
 forms=[(x,y,3,39,1)for x,y in zip(Y0,co)]
 w=Y0[0]-Y0[1];wc=co[0]-co[1]
 for j,t in enumerate(tri):
  m=np.array([t>>h&1 for h in range(n)]);s=(-1)**j
  forms.append((Aj@m-s*w,-z@m-s*wc,3,39,0))
 for named,x,Q,cost,gu in forms:
  if max(named)>1 or min(named)<(-1 if gu else -2) or sum(named*(named+1)//2)>3:return
  marked=np.flatnonzero(named==1)
  ne=sum(zz[u,v] for u,v in combinations(marked,2))
  if ne and min(named)<-1:return
  if len(marked)==3 and ne not in (0,3):return
  ok&=(x>=(-1 if gu else -2))&(x<=1)&(x*(x+1)//2<=3-sum(named*(named+1)//2))
  if ne and len(marked)==2:ok&=(x!=1)|((z[:,marked].sum(axis=1))==2)
  if not ne and len(marked)>=2:ok&=(x!=1)|((z[:,marked].sum(axis=1))==0)
  for h in marked:ok&=(x!=-2)|(z[:,h]==1)
  for h in np.flatnonzero(named==-2):ok&=((x!=1)|(z[:,h]==1))&((x!=-1)|(z[:,h]==0))
 # Both additional physical prisms sharing the leaf pair: their indicator sum is binary,
 # supported on J-negative, fixed-leaf-zero sites with one K neighbor. D chi = 2D1_P.
 pm=np.array([p>>j&1 for j in range(n)]);kp=np.array([0]*18+[1]*3)
 Dp=3*pm-zz@pm;J=-1-Dp; Jx=-1+z@pm
 z0,z0x,*_=forms[2+a]
 can=(J==-1)&(pm==0)&(z0==0)&(zz@kp==1);cx=(Jx==-1)&(x0:=((z0x==0)&(z@kp==1)))
 chi=np.array([subset>>j&1 for j in range(n)],dtype=int)
 if np.any((chi>0)&~can):return
 if any(zz[j,k] and J[j]==J[k]==-1 and chi[j]!=chi[k]for j,k in combinations(range(n),2)):return
 left=3*chi-2*Dp-zz@chi
 if min(left)<0:return
 both=np.flatnonzero(ok)
 candidates=[];status=[]
 for ix in both:
  for cval in (0,1):
   if cval and not cx[ix]:continue
   if (Jx[ix]==-1 and any(z[ix,j] and (chi[j]!=cval) for j in np.flatnonzero(J==-1))):continue
   if cval and np.any(z[ix]>left):continue
   if labels and cval and any(z[ix,18+t] and z[ix,j] and zz[j,18+t] and J[j]==0 for t in range(3) for j in range(18)):continue
   candidates.append(ix);status.append(cval)
 if not candidates:return
 if labels:return [(int(k),ool[int(ix)]) for k,ix in zip(status,candidates)]
 ok=np.array(candidates,dtype=int)
 vchi=np.array(status,dtype=int)
 if len(ok)==0:return
 z=z[ok];q=q[ok];extG=extG[ok]
 M=[];T=[]
 def row(w,h):M.append(w);T.append(h)
 row(np.ones(len(z)),99-n)
 for j,nr in ep.items():row(q==j,nr)
 need=12*np.eye(n,dtype=int)+2-zz-zz@zz
 for i in range(n):
  for j in range(i+1):row(z[:,i]*z[:,j],need[i,j])
 row(extG,9-namedG.sum());row(vchi,12-sum(chi))
 for j in range(n):row(vchi*z[:,j],left[j])
 for j in range(n):row(z[:,j]*extG,refG[j])
 for h,x,Q,cost,gu in forms:
  x=x[ok];row(x,-11*Q-h.sum());row(x*x,cost-h@h)
  for j in range(n):row(z[:,j]*x,-4*h[j]-2*Q-zz[j]@h)
 return np.array(M,dtype=int),np.array(T,dtype=int)
def subchoices(i,b):
 P,G,E,L=b;R,e,D,Y,C,a,bb,pp,dom=run0(i);T=1<<a|3<<(6+2*a);ys=Y+[C(m&63)for m in G[18:]]
 can=[]
 for j,m in enumerate(G):
  Z=3*((T>>j)&1)-(T&m).bit_count()-(-1)**a*(ys[j][0]-ys[j][1])
  if not(P>>j&1) and not(m&P) and (m>>18).bit_count()==1 and Z==0:can.append(j)
 for v in range(1<<len(can)):yield sum(1<<j for h,j in enumerate(can) if v>>h&1)
