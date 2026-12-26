from pathlib import Path
from functools import cache
from itertools import product,combinations,combinations_with_replacement
from collections import Counter,defaultdict
import numpy as np,sys,json,base64,zlib
from importlib.util import spec_from_file_location,module_from_spec
PS=Path(sys.argv[3])/'verify.py'
spec=spec_from_file_location('prior118',PS);ss=module_from_spec(spec);spec.loader.exec_module(ss)
def dot(p,q):return sum(a*b for a,b in zip(p,q))%7
@cache
def pats2(n,d):
 return np.array([np.bincount(a,minlength=n)for a in combinations_with_replacement(range(n),d)],np.int8)
def M0(B,pop=((6,9),(7,26)),meta=False):
 # Group equal colors; all energy-8 sites are silent on physical family C.
 C={(x,y):cnt for x,y,cnt in B};a,b=[j for j in C if dot(j,j)==1 for _ in range(C[j])];y,=[j for j in C if dot(j,j)==3];
 ls=[(0,0)]+list(C);n=np.array([1]+[C[j]for j in ls[1:]],np.int16);v=np.array(ls,np.int16);g=len(n)
 norm=np.array([dot(j,j)for j in ls]);sil=np.flatnonzero(norm==1)
 Q=[];K=[];eps=np.array([[0,8,2,10,4,12,6][x]for x in norm],np.int16)
 mdeg={d for d,k in pop}; M=sum(d*d*k for d,k in pop)
 for d in sorted(set((2,3,4,5,6))|mdeg):
  T=pats2(g,d);T=T[np.all(T<=n,axis=1)];sw=T@v%7;ts=sw[:,0]*7+sw[:,1]
  if d<=6:
   q=T[ts==0];Q.extend(q);K.extend([-1]*len(q))
  if d not in mdeg:continue
  for i in range(g):
   tv=(3*v[i])%7;q=T[(ts==(tv[0]*7+tv[1]))&(T[:,i]<n[i])]
   Q.extend(q);K.extend([i]*len(q))
 Q=np.array(Q,np.int16).T;K=np.array(K,np.int16)
 if set(K)!=set(range(-1,g)):return None
 ds=Q.sum(0);ut=Q[sil].sum(0);E=[];b=[];I=[];rhs=[];ki=np.maximum(K,0);keep=np.ones(len(K),bool)
 def eq(row,vv):E.append(row.astype(np.int16));b.append(int(vv))
 def ub(row,vv):I.append(row.astype(np.int16));rhs.append(int(vv))
 for j,x in enumerate([64,*n]):eq(K==j-1,x)
 for j in range(g):eq(Q[j],14*n[j])
 for i,j in combinations(range(g),2):eq((K==i)*Q[j]-(K==j)*Q[i],0)
 for i in range(g):
  for j in range(i+1):
   eq((Q[i]*(Q[i]-1)+(K==i)*Q[i]) if i==j else (Q[i]*Q[j]+(K==i)*Q[j]),2*n[i]*(n[i]-1) if i==j else 2*n[i]*n[j])
 for d,k in pop:eq((K>=0)&(ds==d),k)
 eq((K<0)*ds**2,2634-M);ub((K<0)&(ds==6),1);keep &= ~((K<0)&(ds-ut==1))
 l0=-(eps[:,None]+eps)//2;dotmatrix=v@v.T%7
 def lower(lb):
  z=lb+(dotmatrix-lb)%7
  for i in range(g):
   for j in range(g):
    while z[i,j]%(2**(int(i in sil)+int(j in sil))):z[i,j]+=7
  return z
 mm=lower(l0);free=lower(l0-4);diff=mm-free
 wb=np.sum(mm[ki].T*Q,axis=0)+4*eps[ki]
 ns=[];reductions=[];maski=(K>=0)
 for ix in range(3):
  rem=np.full(len(K),2*ix,np.int64);disc=np.zeros(len(K),np.int64)
  for dlt in (28,14,7):
   cc=np.sum(Q*(diff[ki].T==dlt),axis=0);delt=np.minimum(rem,cc);disc+=dlt*delt;rem-=delt
  reductions.append(disc)
 mt=(wb>0).astype(np.int16)+(wb>reductions[1]).astype(np.int16)
 keep &= (~maski)|(wb<=reductions[2])
 mt=np.maximum(mt,ds-7);ub(maski*mt,6)
 keep &= ~((K>=0)&np.isin(K,sil)&(ds!=7))
 # Matrix-star incidence shell selectors, valid independently of internal triangle layout.
 # At every 2-cap the projected colors must be opposite; no structural upper/lower inventory assumed.
 # Native signed-lift budget for each of the 24 scalar projections.
 for tx,ty in [(1,j)for j in range(7)]+[(0,1)]:
  phi=(v[:,0]*tx+v[:,1]*ty)%7
  for f in (1,2,3):
   x=(phi*f+3)%7-3;ce=x[ki];av=int(x@n)//7;s2=int((x*x)@n);lo,hi=ss.m.norms(av,s2%7);tot=s2+4*av*av
   assert int(x@n)%7==0
   w=x@Q+4*ce;assert not np.any(w%7);z=w//7;yy=ce-z;ylo=np.full(len(K),lo,np.int16);zlo=np.full(len(K),hi,np.int16)
   for mult in (-2,-1,1,2):
    l1,l2=ss.m.norms(av-mult,s2%7)
    ylo=np.maximum(ylo,l1+2*mult*(7*yy+2*av)-23*mult*mult);zlo=np.maximum(zlo,l2+2*mult*(7*z+2*av)-30*mult*mult)
   rng=tuple(range(lo,tot-hi+1,14))
   if not rng:return None
   keep &= np.any([(ylo<=u)&(zlo<=tot-u)for u in rng],axis=0)
   ub(-yy*yy,-lo);ub(yy*yy,tot-hi)
 if set(K[keep])!=set(range(-1,g)):return None
 return np.array(E)[:,keep],np.array(b),np.array(I)[:,keep],np.array(rhs),K[keep],Q[:,keep],v,n

@cache
def pats2(n,d):
 return np.array([np.bincount(a,minlength=n)for a in combinations_with_replacement(range(n),d)],np.int8)
def M3(B,pop=((6,9),(7,26)),meta=False):
 # Group equal colors; all energy-8 sites are silent on physical family C.
 C={(x,y):cnt for x,y,cnt in B};a,b=[j for j in C if dot(j,j)==1 for _ in range(C[j])];y,=[j for j in C if dot(j,j)==3];
 ls=[(0,0),y,a,b]+[j for j in C if dot(j,j)==6];n=np.array([1]*4+[C[j]for j in ls[4:]],np.int16);v=np.array(ls,np.int16);g=len(n)
 norm=np.array([dot(j,j)for j in ls]);sil=np.flatnonzero(norm==1)
 Q=[];K=[];eps=np.array([[0,8,2,10,4,12,6][x]for x in norm],np.int16)
 mdeg={d for d,k in pop}; M=sum(d*d*k for d,k in pop)
 for d in sorted(set((2,3,4,5,6))|mdeg):
  T=pats2(g,d);T=T[np.all(T<=n,axis=1)];sw=T@v%7;ts=sw[:,0]*7+sw[:,1]
  if d<=6:
   q=T[ts==0];Q.extend(q);K.extend([-1]*len(q))
  if d not in mdeg:continue
  for i in range(g):
   tv=(3*v[i])%7;q=T[(ts==(tv[0]*7+tv[1]))&(T[:,i]<n[i])]
   Q.extend(q);K.extend([i]*len(q))
 Q=np.array(Q,np.int16).T;K=np.array(K,np.int16)
 if set(K)!=set(range(-1,g)):return None
 ds=Q.sum(0);ut=Q[sil].sum(0);E=[];b=[];I=[];rhs=[];ki=np.maximum(K,0);keep=np.ones(len(K),bool)
 def eq(row,vv):E.append(row.astype(np.int16));b.append(int(vv))
 def ub(row,vv):I.append(row.astype(np.int16));rhs.append(int(vv))
 for j,x in enumerate([64,*n]):eq(K==j-1,x)
 for j in range(g):eq(Q[j],14*n[j])
 for i,j in combinations(range(g),2):eq((K==i)*Q[j]-(K==j)*Q[i],0)
 for i in range(g):
  for j in range(i+1):
   eq((Q[i]*(Q[i]-1)+(K==i)*Q[i]) if i==j else (Q[i]*Q[j]+(K==i)*Q[j]),2*n[i]*(n[i]-1) if i==j else 2*n[i]*n[j])
 for d,k in pop:eq((K>=0)&(ds==d),k)
 eq((K<0)*ds**2,2634-M);ub((K<0)&(ds==6),1);keep &= ~((K<0)&(ds-ut==1))
 l0=-(eps[:,None]+eps)//2;dotmatrix=v@v.T%7
 def lower(lb):
  z=lb+(dotmatrix-lb)%7
  for i in range(g):
   for j in range(g):
    while z[i,j]%(2**(int(i in sil)+int(j in sil))):z[i,j]+=7
  return z
 mm=lower(l0);free=lower(l0-4);diff=mm-free
 wb=np.sum(mm[ki].T*Q,axis=0)+4*eps[ki]
 ns=[];reductions=[];maski=(K>=0)
 for ix in range(3):
  rem=np.full(len(K),2*ix,np.int64);disc=np.zeros(len(K),np.int64)
  for dlt in (28,14,7):
   cc=np.sum(Q*(diff[ki].T==dlt),axis=0);delt=np.minimum(rem,cc);disc+=dlt*delt;rem-=delt
  reductions.append(disc)
 mt=(wb>0).astype(np.int16)+(wb>reductions[1]).astype(np.int16)
 keep &= (~maski)|(wb<=reductions[2])
 mt=np.maximum(mt,ds-7);ub(maski*mt,6)
 # Matrix-star incidence shell selectors, valid independently of internal triangle layout.
 # At every 2-cap the projected colors must be opposite; no structural upper/lower inventory assumed.
 # Native signed-lift budget for each of the 24 scalar projections.
 for tx,ty in [(1,j)for j in range(7)]+[(0,1)]:
  phi=(v[:,0]*tx+v[:,1]*ty)%7
  for f in (1,2,3):
   x=(phi*f+3)%7-3;ce=x[ki];av=int(x@n)//7;s2=int((x*x)@n);lo,hi=ss.m.norms(av,s2%7);tot=s2+4*av*av
   assert int(x@n)%7==0
   w=x@Q+4*ce;assert not np.any(w%7);z=w//7;yy=ce-z;ylo=np.full(len(K),lo,np.int16);zlo=np.full(len(K),hi,np.int16)
   for mult in (-2,-1,1,2):
    l1,l2=ss.m.norms(av-mult,s2%7)
    ylo=np.maximum(ylo,l1+2*mult*(7*yy+2*av)-23*mult*mult);zlo=np.maximum(zlo,l2+2*mult*(7*z+2*av)-30*mult*mult)
   rng=tuple(range(lo,tot-hi+1,14))
   if not rng:return None
   keep &= np.any([(ylo<=u)&(zlo<=tot-u)for u in rng],axis=0)
   ub(-yy*yy,-lo);ub(yy*yy,tot-hi)
 if set(K[keep])!=set(range(-1,g)):return None
 return np.array(E)[:,keep],np.array(b),np.array(I)[:,keep],np.array(rhs),K[keep],Q[:,keep],v,n
from time import monotonic

from itertools import combinations,product,combinations_with_replacement
from functools import cache
from collections import Counter,defaultdict
def root_options(V,N,h,other,marked,clone):
 norm=[dot(i,i)for i in V];eps=[[0,8,2,10,4,12,6][k]for k in norm];g=len(N);ds=[dot(p,V[h])for p in V];goal=3*np.array(V[h])%7
 T=pats2(g,7);hp=np.array(N);hp[h]-=1;q=T[np.all(T<=hp,axis=1)&np.all((T@V)%7==goal,axis=1)]
 @cache
 def ek(i,j,f):
  floor=-(eps[i]+eps[j])//2-4*f
  # receive valid actual K values at an edge, without demanding realization
  lo=ss.m.norms(2,dot((V[i]+V[j])%7,(V[i]+V[j])%7))[0]
  dif=(V[i]-V[j])%7;mn=ss.m.norms(0,dot(dif,dif))[0];vv=[]
  for k in range(floor,(56+eps[i]+eps[j])//2+1):
   if k%7!=dot(V[i],V[j]) or k%(2**(int(norm[i]==1)+int(norm[j]==1))):continue
   nr=56+eps[i]+eps[j]-2*k
   if nr<mn:continue
   if 36+eps[i]+eps[j]+2*k<lo:continue
   vv.append(k)
  return tuple(vv)
 @cache
 def tail(i,mate,h): # five residual mixed neighbors at a sole-triangle high mate
  cap=N.copy()
  for j in (i,mate,h):cap[j]-=1
  # Coordinate budget DP, not a local-layout assumption
  D={(0,0,0):0}
  for j in range(g):
   if not cap[j]:continue
   vs=ek(i,j,0)
   if not vs:continue
   low=min(vs);cc={}
   for (d,x,y),vv in D.items():
    for t in range(min(int(cap[j]),5-d)+1):
     kk=(d+t,(x+t*int(V[j,0]))%7,(y+t*int(V[j,1]))%7);ww=vv+t*low;cc[kk]=min(ww,cc.get(kk,10**4))
   D=cc
  f=(3*V[i]-V[mate]-V[h])%7
  return D.get((5,int(f[0]),int(f[1])),10**4)
 @cache
 def tx(i,j):
  if h in (i,j) or other in (i,j):return ()
  if clone and (i==0 or j==0):return () # sole live zero mod4 p cannot be a twin to its triangle mate
  if clone and (eps[i]-eps[j])%4:return ()
  p3=(V[h]+V[i]+V[j])%7;mn=ss.m.norms(3,dot(p3,p3))[0]
  ret=[]
  for x,y,z in product(ek(h,i,1),ek(h,j,1),ek(i,j,1)):
   if clone and (x-y)%4:continue
   if clone and (eps[i]+eps[j]-2*z)%8:continue
   q3=39+eps[h]+eps[i]+eps[j]+2*(x+y+z)
   if q3<mn:continue
   good=True
   for a,b,c,k,l,r in [(h,i,j,x,y,z),(h,j,i,y,x,z),(i,j,h,z,x,y)]:
    f=(V[a]+V[b]-V[c])%7;sqn=79+eps[h]+eps[i]+eps[j]+2*(k-l-r)
    if sqn<ss.m.norms(1,dot(f,f))[0]:good=False;break
   if clone and (x+z+tail(i,j,h)>-4*eps[i] or y+z+tail(j,i,h)>-4*eps[j]):good=False
   if good:ret.append(x+y)
  return tuple(sorted(set(ret)))
 @cache
 def free(seq):
  arr={0}
  for j in seq:arr={a+b for a in arr for b in ek(h,j,0)}
  return arr
 @cache
 def parts(seq,t,lo=(0,0)):
  if not t:return sorted(free(seq))
  S=set()
  for a,b in set(combinations(seq,2)):
   if (a,b)<lo:continue
   vals=tx(a,b)
   if not vals:continue
   q=list(seq);q.remove(a);q.remove(b)
   for u in parts(tuple(q),t-1,(a,b)):
    for w in vals:S.add(u+w)
  return S
 out=[]
 for row in q:
  seq=tuple(np.repeat(np.arange(g),row))
  if -32 in parts(seq,marked):out.append(row)
 return np.array(out,np.int16).reshape((-1,g))
def root_board(B):
 C={(x,y):n for x,y,n in B};a,b=[j for j in C if dot(j,j)==1 for _ in range(C[j])];y,=[j for j in C if dot(j,j)==3]
 V=np.array([(0,0),y,a,b]+[j for j in C if dot(j,j)==6],np.int16);N=np.array([1,1,1,1]+[C[tuple(j)]for j in V[4:]])
 z={}
 for ia,ib in [(1,0),(0,1),(2,0),(0,2),(1,1)]:
  r=root_options(V,N,2,3,ia,ia+ib==2);s=root_options(V,N,3,2,ib,ia+ib==2)
  if not len(r) or not len(s):continue
  # Case independent: same physical membership for two centers and 0 or 2 common, not 1 when mark budget positive.
  pairs=[]
  for i,cr in enumerate(r):
   same=s[:,2]==cr[3];common=np.minimum(s,cr).sum(1)
   dup=np.maximum(0,s+cr-N).sum(1)
   ok=same & ( (cr[3]==1)&(dup==0) | (cr[3]==0) & ((dup==0) | ((dup<=2)&(common>=2))))
   for j in np.flatnonzero(ok):pairs.append((i,int(j)))
  if ia+ib==1:pairs=[(i,j)for i,j in pairs if r[i,3]==0]
  if pairs:z[ia,ib]=(r,s,pairs)
 return z

def rootmask(vv,z,tag):
 E,b,I,c,K,Q,V,N=vv;ia,ib=tag;r,s,pairs=z
 rnow={tuple(r[ii]) for ii,jj in pairs};snow={tuple(s[jj])for ii,jj in pairs}
 allowed=np.ones(len(K),bool)
 for i in np.flatnonzero((K==2)|(K==3)):
  if tuple(Q[:,i])not in (rnow if K[i]==2 else snow):allowed[i]=False
 # Root condition projects on all inner graph stars, including correct opposite endpoint relation.
 have_r={idx for tmp in rnow for idx,n in enumerate(tmp)if n}
 have_s={idx for tmp in snow for idx,n in enumerate(tmp)if n}
 uni=(K<0)|np.isin(K,list(have_r))|(Q[2]==0)
 uni&=(K<0)|np.isin(K,list(have_s))|(Q[3]==0)
 allowed &= uni
 if not set(K[allowed])==set(K):return None
 return E[:,allowed],b,I[:,allowed],c,K[allowed],Q[:,allowed],V,N

from itertools import chain

def pairspec(r,s,n):
 a=int(r[3]);assert a==s[2]
 lo=np.maximum(r+s-n,0);hi=np.minimum(r,s);ix=np.flatnonzero(hi>lo)
 # Since at least one root triangle exists and both are high, no root-R single common (2 units would cost), and an inner cap for adjacent roots is impossible.
 for x in product(*(range(int(lo[i]),int(hi[i])+1)for i in ix)):
  counts=lo.copy();counts[ix]=x;total=int(sum(counts))
  if (a and total==0)or(not a and total in (0,2)):yield counts
def exactpair(mat,r,s,cc):
 E,b,I,c,K,Q,V,n=mat;g=len(n);u=Q[2];w=Q[3]
 keep=np.ones(len(K),bool);keep&=(K!=2)|np.all(Q.T==r,axis=1);keep&=(K!=3)|np.all(Q.T==s,axis=1)
 AA=[];bb=[];both=(u==1)&(w==1)
 for j in range(g):
  for ua,ub,num in ((0,0,n[j]-r[j]-s[j]+cc[j]),(0,1,s[j]-cc[j]),(1,0,r[j]-cc[j]),(1,1,cc[j])):
   if num<0:return None
   cls=(K==j)&(u==ua)&(w==ub)
   if num==0:keep&=~cls
   elif not np.any(cls):return None
   else:AA.append(cls);bb.append(num)
 a=int(r[3]); o=2-a-int(sum(cc));z=(K<0)&both
 if not o:keep&=~z
 elif not np.any(z):return None
 else:AA.append(z);bb.append(o)
 if set(K[keep])!=set(range(-1,g)):return None
 return np.vstack([E[:,keep],np.asarray(AA)[:,keep]]),np.r_[b,bb],I[:,keep],c,K[keep],Q[:,keep],V,n
