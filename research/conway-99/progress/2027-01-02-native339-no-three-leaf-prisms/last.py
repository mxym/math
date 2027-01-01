from rim import *
import numpy as np
def mat(data,x,orient=None):
 p,G,ep,L,uds,ee=data;ep=dict(ep);i=1
 R,e,D,Y,C,a,b,pp,dm=run0(i)
 base=21
 for j,m in enumerate(x):
  u=m|1<<(18+j//2)
  u|=sum(1<<(base+k) for k in range(j) if k//2==j//2 or (j-k)%2==0)
  r=u&63;ep[r]-=1;G=add(G,u)
 if min(ep.values())<0:return
 n=len(G);ok=[]
 # outside full P2 contacts: Jzero exactly one, residual Jneg none
 for ch,(r,u) in uds:
  if not ep[r]:continue
  for k in (range(6) if u&p else (-1,)):
   m=u|((1<<(base+k)) if k>=0 else 0)
   if any((m&g).bit_count()+((m>>h)&1)>2 for h,g in enumerate(G)):continue
   ok.append((ch,r,m))
 z=np.array([[m>>j&1 for j in range(n)] for ch,r,m in ok],dtype=int);chi=np.array([ch for ch,r,m in ok],dtype=int);q=np.array([r for ch,r,m in ok],dtype=int)
 core=np.array([[m>>j&1 for j in range(n)] for m in G],dtype=int)
 need=12*np.eye(n,dtype=int)+2-core-core@core
 if need.min()<0:return
 h1,h2=np.tril_indices(n,-1)
 ban=(need[h1,h2]==0);go=~(z[:,h1[ban]]*z[:,h2[ban]]).any(axis=1);z=z[go];chi=chi[go];q=q[go]
 if not len(z):return
 pn=np.array([p>>h&1 for h in range(n)]);dp=3*pn-core@pn;grid=np.array([h in (18,19,20) or ((g>>18)&7).bit_count()==2 for h,g in enumerate(G)],dtype=int);gx=(z[:,18:21].sum(axis=1)==2).astype(int)
 if (1+3*grid-core@grid<0).any():return
 go=(z@grid<=1+3*gx)
 YN=np.array(Y+[C(m&63) for m in G[18:]]).T;YE=np.array([C(int(r))for r in q]).T
 forms=[(a,b,3,39,-1)for a,b in zip(YN,YE)]
 for j in range(6):
  t=1<<j|3<<(6+2*j);tn=np.array([t>>h&1 for h in range(n)])
  forms.append((3*tn-core@tn-(-1)**j*(YN[0]-YN[1]),-z@tn-(-1)**j*(YE[0]-YE[1]),3,39,-2))
 if orient is not None:
  tn=np.array([int(h>=21 and (h-21)%2==orient) for h in range(n)])
  app,xp,*_=forms[2+a];forms.append((3*tn-core@tn-app,-z@tn-xp,0,42,-1))
 for v,w,Q,cost,mn in forms:
  if max(v)>1 or min(v)<mn:return
  go&=(w>=mn)&(w<=1)
  if Q==0:continue
  hhi=np.flatnonzero(v==1);db=np.flatnonzero(v==-2)
  if np.sum(v*(v+1)//2)>3:return
  go&=(w*(w+1)//2<=3-np.sum(v*(v+1)//2))
  ne=sum(core[l,k] for l,k in combinations(hhi,2))
  if ne and (len(db) or len(hhi)==3 and ne!=3):return
  if ne and len(hhi)==2:go&=(w!=1)|(z[:,hhi].sum(axis=1)==2)
  if not ne and len(hhi)>=2:go&=(w!=1)|(z[:,hhi].sum(axis=1)==0)
  for h in hhi:go&=(w!=-2)|(z[:,h]==1)
  for h in db:go&=((w!=1)|(z[:,h]==1))&((w!=-1)|(z[:,h]==0))
 if not go.any():return
 z=z[go];q=q[go];chi=chi[go];gx=gx[go]
 M=[];T=[]
 def row(w,h):M.append(w);T.append(h)
 row(np.ones(len(q),dtype=int),99-n)
 for j,nr in sorted(ep.items()):row(q==j,nr)
 for h in range(n):
  for k in range(h+1):row(z[:,h]*z[:,k],need[h,k])
 row(chi,6);row(gx,9-grid.sum())
 for h in range(n):
  row(z[:,h]*chi,-dp[h]);row(z[:,h]*gx,1+3*grid[h]-(core@grid)[h])
 for v,w,Q,cost,mn in forms:
  w=w[go]
  row(w,-11*Q-v.sum());row(w*w,cost-v@v)
  for h in range(n):row(z[:,h]*w,-4*v[h]-2*Q-core[h]@v)
 A=np.array(M,dtype=int);b=np.array(T,dtype=int)
 if np.any((A.min(axis=1)>=0)&(b<0)) or np.any((A.max(axis=1)<=0)&(b>0)):return
 return A,b
