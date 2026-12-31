from pathlib import Path
from collections import Counter
import itertools,collections,numpy as np
pc=int.bit_count
L=set((0,2,4,5,6));R=set((1,3,7,8,9))
from decks import deck
def prepare(i,cores):
 f,n,E,B=cores.core(i);k0=len(n)-(16 if B>=41 else 15);T=f[:,[0,2,4,6]].sum(1)-f[:,[1,3,5,7]].sum(1);X=f[:,0]+f[:,2]-T;Y=f[:,1]+f[:,3]+T
 order=[0,1,2,3]
 for sign in (1,-1):
  js=np.flatnonzero((T==2*sign)&(np.arange(len(T))>=8));js=np.repeat(js,n[js]);assert len(js)==3;js=sorted(js,key=lambda j:int((f[j,:4]<0).astype(int)@(1<<np.arange(4))));order.extend(js)
 order.extend(range(4,8));keys=[]
 for j in range(len(n)):
  if j not in order or n[j]>order.count(j):keys.append((int((f[j,:4]<0).astype(int)@(1<<np.arange(4))),int(X[j]),int(Y[j])))
  else:keys.append(None)
 return f,n,E,B,k0,np.array(order),keys
def common(ctx,g):
 f,n,E,B,k0,order,keys=ctx
 ki,K,pp=g;K=np.array(K);A=np.zeros((14,14),int);A[:10,:10]=(K[:,None]>>np.arange(10))&1;A[:10,10:]=f[order[:10],8:]<0;A[10:,:10]=A[:10,10:].T
 p=collections.Counter({(m,h,j):n for m,h,j,n in pp});HV=np.zeros((14,2),int)
 for a in range(10):HV[a]=[1,2-int(K[a]).bit_count()]if a in L else [2-int(K[a]).bit_count(),1]
 for a in range(10,14):
  m=int(A[a,:10]@(1<<np.arange(10)));v=[z for z,t in p.items()if t and z[0]==m]
  if len(v)!=1 or p[v[0]]!=1:return
  HV[a]=v[0][1:];p[v[0]]-=1
 p=collections.Counter({z:t for z,t in p.items()if t});sp=list(k for k in p if min(k[1:])< -1)
 assert all(p[j]==1 for j in sp);sp.sort()
 if any(k is None for k in order):raise AssertionError
 return A,HV,p,sp
def oc(i,ctx,geom,meta=False):
 f,n,E,B,k0,orig,keys=ctx;cc=common(ctx,geom)
 if cc is None:return
 A,HV,p,sp=cc;T=f[:,[0,2,4,6]].sum(1)-f[:,[1,3,5,7]].sum(1)
 roles=collections.Counter({u:int(n[u])for u in range(k0)if T[u]%2});assert sum(roles.values())==12
 bags=sorted((int(m),h,j)for (m,h,j),k in p.items()if (h+pc(m&117))%2 for _ in range(k));assert len(bags)==12
 opt=[]
 for m,h,j in bags:
  ky=m&15,h+pc(m&112),j+pc(m&896)
  opt.append([u for u in roles if keys[u]==ky])
 if not all(opt):return
 NE=[None]*12;K=geom[1];base=np.c_[f[orig,4:8],HV];idx=np.r_[0,1,2,3,4,5];qs=[2,2,2,2,5,5]
 def rec(k):
  if k<12:
   for u in opt[k]:
    if roles[u] and (not k or bags[k]!=bags[k-1]or NE[k-1]<=u):
     NE[k]=u;roles[u]-=1;yield from rec(k+1);roles[u]+=1
   return
  z=np.array(NE,int);fp=np.array([list((m>>np.arange(10))&1)+list((f[u,8:]<0).astype(int))for u,(m,h,j)in zip(z,bags)])
  G=np.block([[A,fp.T],[fp,np.zeros((12,12),int)]])
  S=np.vstack((base,np.c_[f[z,4:8],np.array(bags)[:,1:]]))
  # The only positive coordinates of every field are already on the 10 centers in this both-five chart.
  targ=2*np.array(qs)+4*S+G@(S>0).astype(int);bal=targ-G@np.maximum(-S,0)
  # A six-positive receipt may have the one extra positive in O. Only an as-yet-unknown O--O edge can add its contribution. This relaxation is not needed in the 5/5 cases.
  extra=(S[14:]>0);bal[14:]+=extra.sum(0)-extra.astype(int)
  if np.min(bal)<0:return
  # Over the fourteen fixed sites, contributions to each degree/codegree cap from the whole O are immutable.
  Y=G@G+G;np.fill_diagonal(Y,0)
  if np.any(Y>2):return
  ds=G@np.r_[np.arange(14)*0,np.ones(12,int)];st=G@np.r_[np.array([2,-2,2,-2,2,2,2,-2,-2,-2,0,0,0,0]),T[z]];tk=np.r_[np.array([2,-2,2,-2,2,2,2,-2,-2,-2,0,0,0,0]),T[z]]
  if np.any((st+4*tk)[:14]):return
  ed=E[np.ix_(z,z)];opts=np.where(ed&2,1,0)
  for h in (4,5):
   if np.any(S[14:,h]>0):opts&=~(((S[14:,h]==1)[:,None]&(S[14:,h]>=0)[None,:])|((S[14:,h]==1)[None,:]&(S[14:,h]>=0)[:,None]))
  # Each has degree exactly 14, of which the named roots consume d_K+leaf hits.
  rA=[int(x)for x in (fp@(1<<np.arange(14)))];b1=[int(x)for x in (A@(1<<np.arange(14)))];tpl=[int(x)for x in (opts@(1<<np.arange(12)))];vals=list(zip(map(int,T[z]),map(int,-st[14:]-4*tk[14:])))
  if meta:yield G,np.c_[f[np.r_[orig,z]],np.r_[HV,np.array(bags)[:,1:]]],z,tuple(bags),p,tk,opts
  else:yield b1,rA,tpl,vals,bal[14:].tolist(),np.maximum(-S[14:],0).tolist()
 yield from rec(0)
def opts(i,ctx):
 f,n,E,B,k0,org,ks=ctx
 W=f[:,4:8].sum(1)-f[:,:4].sum(1);O=np.r_[np.repeat(np.where(W==1)[0],n[W==1]),np.repeat(np.where(W==-1)[0],n[W==-1])]
 assert len(O)==12;rr=np.array(list(range(4))+[a for a in range(len(n))if W[a]==-2 for _ in range(n[a])]);assert list(rr[:8])==list(range(8)) and len(rr)==26;G=np.zeros((26,26),int);G[:,:4]=f[rr,:4]<0;G[:4,:]=G[:,:4].T;K=f[:8,:4]<0
 w=W[O];fo=f[O];fixed=np.c_[fo[:,:4]<0,fo[:,8:12]<0].astype(int);nums=[];opt=[]
 for a,k in enumerate(O):
  dr=fixed[a];ds=[];cm=2-dr[:4]-dr@K.astype(int);bo=4+4*f[k,4:8]+dr@f[:8,4:8]
  go=deck(f,n,E,k0,rr,int(k))[0]
  for m in range(64):
   if pc(m)%2:continue
   v=np.array([((m if a>=6 else m<<6)>>j)&1 for j in range(12)]);diag=2*W[k]+4+(v@w)//2-int(dr[4:].sum());tar=cm-v@fixed[:,:4];bn=bo+v@fo[:,4:8]
   if np.any((E[k,O]&(1<<v))==0)or np.min(2-dr-(dr@G[:8,:8]+v@fixed))<0:continue
   if go(diag,tuple(tar),tuple(bn),14-int(dr.sum()+v.sum()))is None:continue
   ds.append(m)
  opt.append(ds)
 return O,fo,fixed,opt
def kmarks(i,ctx,gg):
 if True:
  f,n,E,B,k0,org,_=ctx;W=f[:,4:8].sum(1)-f[:,:4].sum(1);O=np.r_[np.repeat(np.where(W==1)[0],n[W==1]),np.repeat(np.where(W==-1)[0],n[W==-1])]
  seen=set()
  for gs in [gg]:
   for g in gs:
    for G,F,z,bs,pp,tk,op in oc(i,ctx,g,True):
     if not all(G[a,14:]@W[z]==2*G[4,7]for a in(4,7)):continue
     base=np.argsort(z,kind='stable');ref=np.argsort(O,kind='stable');pi0=np.zeros(12,int);pi0[ref]=base
     gr=[np.flatnonzero(O==r)for r in sorted(set(O))if np.count_nonzero(O==r)>1]
     for dirs in itertools.product(*[itertools.permutations(v)for v in gr]):
      p=pi0.copy()
      for ll,dd in zip(gr,dirs):p[ll]=pi0[list(dd)]
      fp=G[:14,14:][:,p]@(1<<np.arange(12));k0s=G[:14,:14]@(1<<np.arange(14))
      tar=(-4*tk[14:]-G[14:,:14]@tk[:14])[p]
      full=tuple(map(int,np.r_[tar,fp,k0s]));seen.add(full)
  return sorted(seen)
