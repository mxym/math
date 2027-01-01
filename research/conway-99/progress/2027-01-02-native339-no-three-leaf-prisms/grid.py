from rim import *

import numpy as np
from pathlib import Path
import json,sys
def mat(i,board):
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
 if not ok.any():return
 z=z[ok];q=q[ok];extG=extG[ok]
 M=[];T=[]
 def row(w,h):M.append(w);T.append(h)
 row(np.ones(len(z)),99-n)
 for j,nr in ep.items():row(q==j,nr)
 need=12*np.eye(n,dtype=int)+2-zz-zz@zz
 for i in range(n):
  for j in range(i+1):row(z[:,i]*z[:,j],need[i,j])
 row(extG,9-namedG.sum())
 for j in range(n):row(z[:,j]*extG,refG[j])
 for h,x,Q,cost,gu in forms:
  x=x[ok];row(x,-11*Q-h.sum());row(x*x,cost-h@h)
  for j in range(n):row(z[:,j]*x,-4*h[j]-2*Q-zz[j]@h)
 return np.array(M,dtype=int),np.array(T,dtype=int)
