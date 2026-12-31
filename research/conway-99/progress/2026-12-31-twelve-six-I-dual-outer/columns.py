import sys,numpy as np,itertools,collections,time,functools
from scipy import sparse
from pathlib import Path as P
def admiss(q,n):
 if n<11*abs(q)or(n-q)%2:return False
 if q==0:return n==0 or n>=14 and n not in (16,24,26)
 if abs(q)==1:return n>=23
 if abs(q)==2:return n==22 or n==26 or n>=32
 return True

ar=np.arange(26);pairs=np.array(list(itertools.combinations(ar,2))).T
def orbs(A,wh):
 pool=[np.flatnonzero(wh==u) for u in dict.fromkeys(wh)];maps=[]
 # Within a bipartite I sector distinct shores jointly permute; elsewhere independent.
 for vs in pool:
  if len(vs)<=1:continue
  cn=set()
  for v in vs:
   cn.update(wh[np.flatnonzero(A[v]&(ar>=8))])
  cn-=set(wh[vs]);others=[v for v in pool if v[0]>=8 and wh[v[0]]in cn]
  for vals in itertools.product(*[list(itertools.permutations(t))for t in [vs]+others]):
   perm=ar.copy()
   for t,w in zip([vs]+others,vals):perm[t]=w
   if not np.array_equal(perm,ar)and np.array_equal(A,A[np.ix_(perm,perm)]):maps.append(perm)
 maps=np.array(maps,dtype=int).reshape((-1,26));pa={(int(x),int(y)):k for k,(x,y)in enumerate(pairs.T)}
 def orb(ix):
  n=26 if ix==0 else 325;uu=list(range(n))
  def r(x):
   while uu[x]!=x:uu[x]=uu[uu[x]];x=uu[x]
   return x
  for perm in maps:
   yp=perm if ix==0 else [pa[tuple(sorted((perm[x],perm[y])))]for x,y in pairs.T]
   for a,b in enumerate(yp):uu[r(a)]=r(b)
  return np.array([r(i)for i in range(n)])
 vo=orb(0);po=orb(1)
 # use local component-wise orbit enumeration of binary masks, preserving adjacency across the shores.
 rem=set(range(8,26));factors=[]
 while rem:
  root=min(rem);nodes={root};s=set()
  while s!=nodes:
   s=nodes.copy()
   for j in s:nodes.update(np.flatnonzero(wh==wh[j]));nodes.update(np.flatnonzero(A[j]&(ar>=8)))
  rem-=nodes;ns=np.array(sorted(nodes));perms=set(tuple(np.searchsorted(ns,v[ns])) for v in maps if not np.array_equal(v[ns],ns));perms.add(tuple(range(len(ns))))
  seen=set();options=[]
  for mask in range(1<<len(ns)):
   if mask in seen:continue
   orbit={mask};stack=[mask]
   while stack:
    m=stack.pop()
    for perm in perms:
     q=sum((m>>l&1)<<a for l,a in enumerate(perm))
     if q not in orbit:orbit.add(q);stack.append(q)
   seen.update(orbit);options.append((sum((mask>>j&1)<<e for j,e in enumerate(ns)),len(orbit)))
  factors.append(options)
 mk=np.zeros(1,int);ch=np.ones(1,int)
 for ff in factors:
  tt,kk=np.array(ff,dtype=int).T;mk=(mk[:,None]|tt).ravel();ch=(ch[:,None]*kk).ravel()
 return vo,po,mk,ch
def matrix(obj,E):
 k,A,wh,F,n,sp,pool=obj;S=F[wh];wf=F[:,4:8].sum(1)-F[:,:4].sum(1);W=wf[wh];sg=wf+2*(wf==-2);U=A[:,4:].sum(1)-3*(W==-2)-3*W-4;U2=130-14*k;Z=S[:,0]+S[:,1]-U
 vo,po,mk,ch=orbs(A,wh);q0=n.copy();np.add.at(q0,wh,-1);qty=q0.copy();qty[sp:]=pool;roles=np.flatnonzero(qty>0)
 assert len(E)==len(F)
 Ecore=E[np.ix_(wh,wh)];bad=(Ecore&(1<<A))==0;np.fill_diagonal(bad,False)
 if np.any(bad):return None
 A2=A@A;ia,ib=pairs;cap=2-A-A2;np.fill_diagonal(cap,99); grp=np.unique(vo);pr=np.unique(po);fixmask=mk[:,None]>>ar&1;sr=[];xx=[];hs=[]
 ne=((-1==F[:,:4]).astype(int)@(1<<ar[:4]));leaf=(F[:,8:12]<0).astype(int)@(1<<ar[:4])
 pos=(F[:4,4:8]==1).astype(int);seen=((F[:,:4]<0).astype(int)@pos)
 block=((F[:,4:8]<0)&(seen==0)).astype(int)@(S[:,4:8]<0).astype(int).T+(F[:,4:8]<0).astype(int)@((S[:,4:8]<0)&(seen[wh]==0)).astype(int).T
 for u in roles:
  base=ne[u]+(int(leaf[u])<<4);ok=((mk&sum(1<<j for j in np.flatnonzero(block[u]>0)))==0);ok&=(base&sum(1<<j for j in np.flatnonzero(block[u]>0)))==0
  perm=E[u,wh];ban=int((perm<2)@(1<<ar));must=int((perm==2)@(1<<ar));ok&=(((mk|base)&ban)==0)&(((mk|base)&must)==must)
  masks=(mk|base)[ok];mul=ch[ok];v=(masks[:,None]>>ar)&1;d=v[:,4:].sum(1);rd=14-v.sum(1);uo=d-3*wf[u]-4;sig=sg[u]
  req=2*d-8-4*wf[u];ok=(req>=-(6-(sig==-1)))&(req<=6-(sig==1))&(rd>=0)
  ok&=np.all(v@A+v<=2,axis=1)
  for aa,bb in zip(*np.where(np.tril(cap<=0,-1))):ok&=(v[:,aa]*v[:,bb])==0
  r=4+4*F[u,4:8]+v@S[:,4:8];ok&=(r.min(1)>=0)&np.all(r<=rd[:,None],axis=1)
  for z in np.unique(uo):
   if any(not admiss(2+l,U2+23+2*l*(7*z+4)) or not admiss(l,122-14*k+23+14*l*(F[u,0]+F[u,1]-z)) for l in (-1,1)):ok&=uo!=z
  h=np.where(v.sum(1)>=3,1,np.where(v.sum(1)==2,2,73))*mul;v=v[ok];xx.extend(v);hs.extend(np.minimum(h[ok],qty[u]));sr.extend([u]*len(v))
 if not sr:return None
 v=np.array(xx,dtype=np.int8);u=np.array(sr);h=np.array(hs);dc=v[:,4:].sum(1);uo=dc-3*wf[u]-4;z=F[u,0]+F[u,1]-uo
 import dualgram;ok=dualgram.filter(A,S,wh,n,F,wf,v,u,uo,U,U2)
 v=v[ok];u=u[ok];h=h[ok];uo=uo[ok];dc=dc[ok];z=z[ok]
 if not len(v):return None
 val=[];rhs=[]
 def put(f,b):val.append(sparse.csr_matrix(np.atleast_2d(f)));rhs.extend(np.atleast_1d(b))
 put(np.minimum(u,sp)==np.arange(sp+1)[:,None],np.r_[q0[:sp],pool])
 for mask in (1,2,4,8,3,5,9,6,10,12):
  qq=mask.bit_count();put((u>=sp)&((leaf[u]&mask)==mask),10 if qq==1 else 2-(mask in (3,6,12,9)))
 ww=np.array([v[:,vo==g].sum(1) for g in grp])
 put(ww,[sum((14-A.sum(1))[vo==g])for g in grp])
 for g in pr:
  vv=po==g;put(np.sum(v[:,ia[vv]]*v[:,ib[vv]],1),sum(cap[ia[vv],ib[vv]]))
 for j,(f,s,q)in enumerate(zip(np.c_[F[u],uo].T,np.c_[S,U].T,[1]*4+[2]*4+[1]*4+[2])):
  dem=-4*s-2*q-A@s;put(ww*f,[sum(dem[vo==g])for g in grp])
 put(uo,-22-sum(U));put(uo*uo,U2-U@U)
 # For all 12 old fields, dot U=(dot W - 7 dot sigma)/2: nonzero W roles all fully known.
 put(F[u].T*uo,(F.T@(n*(wf-7*sg)))//2-S.T@U)
 # A sigma=2d_I-8-4W, hence its neighborhood total on the full named block fixes signed odd hits.
 put(ww*sg[u],[sum((2*A[:,4:].sum(1)-8-4*W-A@sg[wh])[vo==g]) for g in grp])

 X=sparse.vstack(val,format='csr');b=np.array(rhs);has=np.diff(X.indptr)>0
 if np.any(b[~has]):return None
 return X[has],b[has],h, (k,len(mk),len(grp),len(pr),v,u,wh,A,vo,po,q0)
