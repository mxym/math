from collections import Counter
import itertools,collections,json,subprocess,os,sys,tempfile
from functools import lru_cache
from itertools import combinations
from pathlib import Path
import numpy as np
from scipy.sparse import csr_matrix,vstack,coo_matrix
from parents4 import parents
Q=np.array([1]*4+[2]*4+[1]*4)
Wco=np.array([-1]*4+[1]*4+[0]*4)
H=Path(__file__).resolve().parent
TMP=tempfile.TemporaryDirectory()
def compile(n):
 p=Path(TMP.name)/n
 if not p.exists():subprocess.run(['c++','-O3','-std=c++17',str(H/(n+'.cc')),'-o',str(p)],check=True)
 return str(p)

def board(r):
 c=r[:20:2];neg=r[1:20:2];R=collections.Counter()
 def add(a,b=1):
  if b:R[tuple(a)]+=b
 for i in range(4):add([3 if i==j else -((i-j)%2)for j in range(4)]+[0 if i==j else -1 if (i-j)%4==2 else 1 for j in range(4)])
 for i in range(4):add([-int(j in(i,(i+1)%4))for j in range(4)]+[-1]*4)
 def role(i,m):return [-int(i==j)for j in range(4)]+[-(m>>j&1)for j in range(4)]
 for i,m in zip(c,neg):add(role(i,m))
 for i in range(4):
  for g in range(5):add(role(i,15^(1<<((2+i)%4))if g==0 else 1<<(g-1)),r[20+5*i+g])
 for m,n in zip((3,5,9,6,10,12),r[40:46]):add(role(-1,m),n)
 add(role(-1,0),51-sum(i<0 for i in c)-sum(r[40:46]))
 S=list(R);N=list(R.values());assert sum(N)==99 and min(N)>0
 G=[[sum(n*s[i]*s[j]for s,n in zip(S,N))for j in range(8)]for i in range(8)]
 for i in range(8):assert G[i][i]==(23 if i<4 else 26)
 return S,N,G

@lru_cache(None)
def population_domain():
 r=list(parents());assert len(r)==3605;return r
@lru_cache(None)
def core(j):
 r=population_domain()[j];ss,ns,gg=board(r);N=len(ss)
 data=[N,*sum(gg,[]),*(u for n,s in zip(ns,ss)for u in (n,*s))]
 out=subprocess.run([compile('all4')],input=' '.join(map(str,data))+'\n',text=True,capture_output=True,check=True).stdout.split()
 assert len(out)==3 and out[0]=='LIVE';oldmask=list(map(int,out[2]));assert len(oldmask)==N*(N+1)//2
 ff=[];n0=[];pp=[]
 def add(i,v,n):
  if n>0:ff.append([*ss[i],*v]);n0.append(n);pp.append(i)
 for i,(s,n)in enumerate(zip(ss,ns)):
  if i<4:add(i,[-int(i in (h,(h+1)%4))for h in range(4)],n)
  elif i<8:add(i,[3*int(h==i-4)for h in range(4)],n)
  elif i==N-1:
   assert s==(0,)*8
   for m in range(15):add(i,[-(m>>h&1)for h in range(4)],1)
  else:
   cs=[h for h in range(4)if s[h]==-1];ms=[h for h in range(4)if s[h+4]==-1]
   v=[-int(len(cs)==len(ms)==1 and ((cs[0]==(h+2)%4 and ms[0]==(h+1)%4)or(cs[0]==(h+3)%4 and ms[0]==h)))for h in range(4)]
   if sum(v):assert sum(v)==-1;add(i,v,1);n-=1
   add(i,[0]*4,n)
 E0=np.zeros((N,N),int);it=iter(oldmask)
 for i in range(N):
  for k in range(i+1):E0[i,k]=E0[k,i]=next(it)
 E=E0[np.ix_(pp,pp)].copy()
 E[np.diag_indices_from(E)]|=1
 return np.array(ff,int),np.array(n0,int),E,int(ns[-1])
def matchings(w,fs,pp,cc,A,bes):
 n=len(w);r=np.arange(10);S=fs[w];m=-S[:,4:8];delta=(S[:,8:]<0).any(1);F=[]
 def rec(t,p):
  if not t:
   # signed bits in each negative tip's matching edge incur a real negative neighbor.
   z=m*m[p];left=bes-z
   if np.min(left)<0:return
   F.append((p.copy(),left));return
  u=(t&-t).bit_length()-1;tt=t^(1<<u)
  for v in range(u+1,10):
   if not tt>>v&1 or A[w[u],w[v]]&2==0 or np.any(m[u]*m[v]>bes[u])or np.any(m[u]*m[v]>bes[v]):continue
   if ((S[u,8:]<0)&(S[v,8:]<0)).any():continue
   p[u]=v;p[v]=u;rec(tt^(1<<v),p)
 p=np.full(10,-1,int);rec(1023,p);return F
@lru_cache(None)
def united(j,c):
 ff,n0,E,nB=core(j);g=None;w=ff@Wco;ri=np.repeat(np.arange(len(n0)),n0);fq=ff[ri]
 N=np.flatnonzero(fq[:,c]==-1);ng=N[N<8];ws=N[N>=8];N=np.r_[ng,ws];NI=ri[N];S=fq[ws];bm=-S[:,4:8];port=-(S[:,8:]).sum(1);bes=bm*np.array([int((k-c)%2==1)for k in range(4)])[None,:]-bm*port[:,None]
 sol=matchings(ri[ws],ff,None,c,E,bes);seen=set();cls=[];kix=[0,1,2,3,8,9,10,11];ma0=[next(r for r,v in enumerate(ng)if v!=u and fq[v,kix[u]]==-1)for u in ng];os=n0.copy()
 for u in [*N,c]:os[ri[u]]-=1
 for p,bd in sol:
  sig=tuple(sorted(tuple(sorted((ri[ws[i]],ri[ws[k]])))for i,k in enumerate(p)if i<k))
  if sig not in seen:seen.add(sig);cls.append(np.r_[ma0,p+4])
 return (ff,n0,g,E,ri,fq,w,N,NI,os,cls),nB
def mak(z,nB,c,mt):
 X,b,eq,h,data=lab(z,c,mt);ff,n,*_=z;ka,p,_=data;v=len(n);k0=v-15;i=np.arange(len(b));keep=(i<84+k0)|(i>=84+v);X=X[keep];b=b[keep];e=eq[keep]
 u=ka>=k0;nb=(ff[ka,8:]==-1).astype(int);a=list(combinations(range(4),2));lev=np.c_[u,u[:,None]*nb,*[u*nb[:,k]*nb[:,l]for k,l in a]].T
 return vstack([X,csr_matrix(lev)],format='csr'),np.r_[b,nB,10,10,10,10,*[2-(k+l)%2 for k,l in a]],np.r_[e,np.ones(11,bool)],h,data
def lab(z,c,mt,do=0):
 f,n,g,E,ri,fq,w,N,NI,os,cls=z; t=len(n);F=f.shape[1];outside=np.flatnonzero(os);pairs=np.array([(i,k)for i in range(14)for k in range(i)if k!=mt[i]],int);C=len(pairs);assert C==84
 L=[];targs=[];cols=[];cols0=[];ii=[];h=[];cap=np.r_[n];aij=(np.eye(14,dtype=int)[pairs[:,0]]+np.eye(14,dtype=int)[pairs[:,1]]);goal=(-4*f[NI]-2*Q-f[ri[c]]-f[NI[mt]]); nr=84+t+14*F
 for k in outside:
  pa=E[k,NI];mask_ok=np.all((pa[None,:]&(1<<aij))!=0,axis=1)
  # Full local root-star neighborhood: each original color anchor has a distinct known -1 degree symbol.
  for s,u in enumerate(N):
   if u<8:mask_ok&=(aij[:,s]==int(f[k,[0,1,2,3,8,9,10,11][u]]==-1))
   if k<8:mask_ok&=(aij[:,s]==int(fq[u,[0,1,2,3,8,9,10,11][k]]==-1))
   # Any outside witness is nonadjacent to two root mates simultaneously, inherent in 'pairs'.
  which=np.flatnonzero(mask_ok);ii.extend(which);cols0.extend([k]*len(which))
 karr=np.array(cols0,int);par=np.array(ii,int)
 rr=[];jj=[];vv=[]
 def put(r,j,v):rr.append(int(r));jj.append(int(j));vv.append(int(v))
 for j,(k,p) in enumerate(zip(karr,par)):
  put(p,j,1);put(84+k,j,1)
  for s in pairs[p]:
   for h,v in enumerate(f[k]):
    if v:put(84+t+int(s)*F+h,j,v)
 n0=len(karr);X=coo_matrix((vv,(rr,jj)),shape=(nr,n0)).tocsr();bb=np.r_[np.ones(84,int),os,goal.ravel()];eq=np.ones(nr,bool);hi=np.ones(n0,int)
 return X,bb,eq,hi,(karr,par,pairs)
def pairmodel(j,c,ia,ib):
 Z,nB=united(j,c); c2=(c+2)%4;ZZ,_=united(j,c2)
 f,n,g,E,ri,fq,w,U,UI,os,cls=Z;V=ZZ[7];A=cls[ia];B=ZZ[-1][ib];k0=len(n)-15;dim=len(n);K=12;fx=np.array([0,1,2,3,8,9,10,11]);hidx=np.array([0,1,2,3,8,9,10,11])
 roots=[c,c2];NE=[U,V];MT=[A,B];NAM=np.sort(np.unique(np.r_[np.arange(8),U,V]));ix={int(u):i for i,u in enumerate(NAM)};nn=len(NAM);assert nn==28;off0=4
 typed=np.c_[np.ones(dim,int),-f];targets=np.c_[np.full(dim,14),4*f+2*Q];actual=len(ri);env=np.ones(actual,bool);env[NAM]=False;capext=n.copy()
 for phys in NAM:capext[ri[phys]]-=1
 # The artificially expanded last block of up to fifteen mask classes has free counts. Use a safe sitewise upper cap and a fixed true total separately.
 capext[k0:]=[nB if i==0 else 10 if i.bit_count()==1 else 2 if i.bit_count()==2 else 1 for i in range(15)];assert all(capext>=0)
 extids=np.flatnonzero(capext>0)
 # Individual interval tests in each signed difference/sum of two of the 13 known features. Weaken all mandatory edges to upper capacities for these quick bounds.
 H0=np.eye(13,dtype=int);H=np.array([*H0,*[H0[i]+t*H0[k]for i in range(13)for k in range(i)for t in (-1,1)]])
 @lru_cache(None)
 def interval(r):
  cnt=capext[(E[r]&2)!=0].copy();cols=np.flatnonzero(E[r]&2); 
  if capext[r] and r>=k0:pass
  p=np.sort(np.repeat(typed[cols]@H.T,cnt,axis=0),axis=0);z=np.zeros((1,H.shape[0]),dtype=int)
  return np.r_[z,np.cumsum(p[:14],axis=0)],np.r_[z,np.cumsum(p[::-1][:14],axis=0)]
 groups=[];rids=[];phys=[];nnms=[];links={};subc=[];lo=0
 def toglobal(M,nei):return np.array([sum(1<<ix[v] for k,v in enumerate(nei) if int(t)>>k&1)for t in M],dtype=np.int64)
 pmats=[]
 for theta in range(2):
  ne=NE[theta];mt=MT[theta];pairs=[(1<<a)|(1<<b)for a in range(14)for b in range(a)if b!=mt[a]];pmats.append(np.array(pairs,int));assert len(pairs)==84
 for u in list(NAM)+[-1-r for r in extids]:
  r=ri[u] if u>=0 else -1-u; dest=len(groups);groups.append(1 if u>=0 else capext[r]);rids.append(r);phys.append(u);bs=[]
  for d in range(2):
   ne=NE[d];mt=MT[d];nm=ri[ne]
   if u==roots[d]:dv=np.array([16383])
   elif u in ne:dv=np.array([1<<int(mt[np.flatnonzero(ne==u)[0]])])
   else:dv=pmats[d]
   raw=(dv[:,None]>>np.arange(14))&1;base=np.ones(len(dv),bool)
   for h,v in enumerate(ne):
    if u==v:continue
    if v<8:base&=(raw[:,h]==int(f[r,fx[v]]==-1))
    if 0<=u<8:base&=(raw[:,h]==int(fq[v,fx[u]]==-1))
    base&=((E[r,nm[h]]&(1<<raw[:,h]))!=0)
   bs.append(toglobal(dv[base],ne))
  common=sum(1<<ix[k] for k in set(U)&set(V)); mult=bs[0][:,None]|bs[1][None,:];ok=(bs[0][:,None]&common)==(bs[1][None,:]&common);add=(int(f[r,c]==-1)<<ix[c]) | (int(f[r,c2]==-1)<<ix[c2]);mm=mult[ok]|add;near=(mm[:,None]>>np.arange(nn))&1
  if u>=0 and len(mm):assert not np.any(near[:,ix[u]])
  # Corners/leaf edges for all physical stations must coincide exactly with known eigenfield coordinates.
  if len(mm):
   st=near[:,:8];fixed=(f[r,hidx]==-1).astype(int);mask=(st==fixed[None,:]).all(1);near=near[mask];mm=mm[mask]
  if len(mm):
   rem=targets[r] - near@typed[ri[NAM]];d0=rem[:,0];l,h=interval(r);mask=(d0>=0)&(d0<len(l));near=near[mask];mm=mm[mask];dd=d0[mask];res=rem[mask]@H.T;mask=(res>=l[dd]).all(1)&(res<=h[dd]).all(1);near=near[mask];mm=mm[mask]
  if not len(mm)and(r<k0 or u>=0):return ('empty',u,r)
  nnms.extend(mm.tolist());subc+= [dest]*len(mm)
 # sparse feature layout
 d=np.array(subc,int);mm=np.array(nnms,int);v=((mm[:,None]>>np.arange(nn))&1).astype(int);gr=len(groups);r=np.array(rids)[d];Xrows=[];bs=[];qs=[]
 def row(y,b,eq=True):
  if not np.any(y) and b==0:return
  Xrows.append(csr_matrix(y[None,:]));bs.append(b);qs.append(eq)
 Bgrp=np.array(rids)>=k0
 for h in range(gr):
  if not Bgrp[h]:row(d==h,groups[h])
 maskB=r>=k0;leaf=(f[r,8:]==-1)
 row(maskB,nB)
 for i in range(4):
  row(maskB&leaf[:,i],10)
  for k in range(i):row(maskB&leaf[:,i]&leaf[:,k],2-(i+k)%2)
 for i,u in enumerate(NAM):
  for t in range(13):row(v[:,i]*typed[r,t],targets[ri[u],t])
  for k in range(i):
   row((d==i)*v[:,k]-(d==k)*v[:,i],0);row(v[:,i]*v[:,k]+(d==i)*v[:,k],2)
 # proposal at least includes mandatory named neighbor pair among neighborhood; further triangles in latest subdivision.
 X=vstack(Xrows,format='csr');hi=np.array(groups)[d];return X,np.array(bs),np.array(qs,bool),hi,(d,mm,r,v,NAM,ri,phys,rids)
def groupcols(z,c,ia,ib,data):
 d,mm,r,v,NAM,ri,phys,rids=data; n=len(d);G=[];ix={int(u):i for i,u in enumerate(NAM)};off=[]
 for th,ind in ((c,ia),(c+2,ib)):
  Z,_=united(z,th); near,mt=Z[7][4:],Z[-1][ind][4:]-4;ls={}
  for i,k in enumerate(mt):
   if i>=k:continue
   u,u2=ix[near[i]],ix[near[k]];a,b=ri[near[i]],ri[near[k]];
   if a>b:a,b=b,a;u,u2=u2,u
   if a==b:G.append([(u,u2)])
   ls.setdefault((a,b),[]).append((u,u2))
  for vals in ls.values():
   for (u,v1),(w,v2)in zip(vals[1:],vals):G.append([(u,w),(v1,v2)])
 acc=np.arange(n);keys={(int(h),int(t)):i for i,(h,t)in enumerate(zip(d,mm))};assert len(keys)==n
 def rep(i):
  while acc[i]!=i:acc[i]=acc[acc[i]];i=acc[i]
  return i
 for p in G:
  m=mm.copy();cc=d.copy()
  for a,b in p:
   x=((mm>>a)^(mm>>b))&1;m^=(x<<a)|(x<<b);cc[d==a]=b;cc[d==b]=a
  lookup=np.fromiter((keys.get((int(v),int(z)),-1)for v,z in zip(cc,m)),int)
  assert np.min(lookup)>=0,p
  for i,t in enumerate(lookup):acc[rep(i)]=rep(t)
 ix,vec=np.unique([rep(i)for i in range(n)],return_inverse=True);return vec,len(ix)
def pt(j,c,a):
 z,_=united(j,c);f,n,g,E,ri,fq,w,U,UI,os,cls=z;S=fq[U[4:]];neg=-S[:,4:8];mt=cls[a][4:]-4;ports=(S[:,8:]<0).any(1);return tuple((neg[:,k]*(int((k-c)%2==1)-ports.astype(int)-neg[mt,k])).sum()for k in range(4))
def propagate(X,b,e,h):
 X=X.tocsr(copy=True);X.eliminate_zeros();assert np.all(X.data==X.data.astype(np.int64)) and np.all(h==h.astype(np.int64)) and np.all(b==b.astype(np.int64));X=X.astype(np.int64);h=h.astype(np.int64);b=b.astype(np.int64);m,n=X.shape
 ls=[f'{m} {n}',' '.join(map(str,h))]
 for i in range(m):
  a0,a1=X.indptr[i:i+2];c=X.indices[a0:a1];z=X.data[a0:a1];ls.append(' '.join(map(str,[b[i],int(e[i]),len(c),*np.c_[c,z].ravel()])))
 a=subprocess.run([compile('bounds')],input='\n'.join(ls),text=True,capture_output=True,check=True).stdout.strip().splitlines()
 if len(a)==1:return a[0]
 return np.fromstring(a[1],sep=' ',dtype=int),np.fromstring(a[2],sep=' ',dtype=int)
