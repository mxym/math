from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
from functools import cache
from itertools import product,combinations,combinations_with_replacement
from collections import Counter
import sys,base64,zlib,json
import numpy as np
p=Path(sys.argv[3])/'verify.py';sp=spec_from_file_location('prior',p);ss=module_from_spec(sp);sp.loader.exec_module(ss)
def dot(a,b):return sum(x*y for x,y in zip(a,b))%7

@cache
def pats2(n,d):
 return np.array([np.bincount(a,minlength=n)for a in combinations_with_replacement(range(n),d)],np.int8)
def M3(B,tps,pop=((6,9),(7,26)),meta=False):
 # Two selected forced sites with even rows are distinguished; the two other unit sites are not assumed binary-active.
 C={(x,y):cnt for x,y,cnt in B};a,b,u,vv=tps
 ls=[(0,0),u,a,b,vv]+[j for j in C6 if j in C];n=np.array([1]*5+[C[j]for j in ls[5:]],np.int16);v=np.array(ls,np.int16);g=len(n)
 norm=np.array([dot(j,j)for j in ls]);sil=np.array([2,3])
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
 eq((K<0)*ds**2,2634-M);ub((K<0)&(ds==6),1);keep &= ~((K<0)&(ds-ut==1)&(Q[1]+Q[4]==0))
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
 keep &= ~(np.isin(K,sil)&(wb>0))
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
from scipy.sparse import vstack,hstack,block_diag,coo_matrix,csr_matrix
from time import monotonic

from typing import NamedTuple
from collections import Counter
from functools import cache
from itertools import combinations_with_replacement,combinations,product
C6=tuple((x,y)for x,y in product(range(7),repeat=2)if (x*x+y*y)%7==6)
def pairtypes(D):
 unit=sorted((x,y)for x,y,c in D if (x*x+y*y)%7==1 for _ in range(c))
 ret=set()
 for i,j in combinations(range(4),2):
  a,b=unit[i],unit[j];o=tuple(v for k,v in enumerate(unit)if k not in(i,j));ret.add((a,b,*o))
 return sorted(ret)
@cache
def regmult(d):
 return tuple(tuple(Counter(q)[k]for k in range(8))for q in combinations_with_replacement(range(8),d))
@cache
def lowprod(a,j,ep):
 u=-(8+ep)//2;k=u+(dot(a,j)-u)%7
 return k if k%2==0 else k+7
@cache
def Cclean(a,w,v):
 # Signature order p,u,v, then eight ordinary colors; the second forced root cannot neighbor this one.
 Z=[]
 for x,y,z in product(range(2),repeat=3):
  d=7-x-y-z;sp=y*lowprod(a,w,8)+z*lowprod(a,v,8)
  tx=(3*a[0]-y*w[0]-z*v[0])%7;ty=(3*a[1]-y*w[1]-z*v[1])%7
  for q in regmult(d):
   if sp+sum(t*lowprod(a,j,6)for t,j in zip(q,C6))!=-32:continue
   if sum(t*j[0]for t,j in zip(q,C6))%7!=tx or sum(t*j[1]for t,j in zip(q,C6))%7!=ty:continue
   Z.append((x,y,z,*q))
 return Z
def cleanpair(D,tps):
 a,b,u,v=tps;di={(x,y):c for x,y,c in D};N=np.array([1,1,1]+[di.get(v,0)for v in C6],np.int16)
 def qual(t):return [r for r in Cclean(t,u,v)if np.all(np.array(r)<=N)]
 r=qual(a);s=qual(b);pairs=[]
 for i,x in enumerate(r):
  for j,y in enumerate(s):
   lo=np.maximum(0,np.array(x)+y-N);hi=np.minimum(x,y)
   if sum(lo)==0 or sum(lo)<=2<=sum(hi):pairs.append((i,j))
 return list(map(np.array,r)),list(map(np.array,s)),pairs

def rrcompress(r,D):
 ds={tuple(x[:2])for x in D};return np.array([[v[0],v[1],0,0,v[2]]+[v[3+i]for i,c in enumerate(C6)if c in ds]for v in r],np.int16)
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

def strict(m,p):
 if p==0:assert m is None;return
 assert m is not None;E,b,I,c=m[:4]
 gap,rhs,entries=p;assert type(gap)is int and gap>=0 and type(rhs)is int
 y=[0]*(len(b)+len(c))
 for i,w in entries:
  assert type(i)is int and type(w)is int and 0<=i<len(y) and w and (i<len(b)or w>0)and y[i]==0;y[i]=w
 mx=max(1,*[int(np.abs(z).max())for z in (E,b,I,c)if z.size]);assert sum(map(abs,y))*mx+99*gap<2**62
 yy=np.asarray(y,np.int64);nb=len(b);z=yy[:nb]@E+yy[nb:]@I
 assert int(z.min())>=-gap and int(yy[:nb]@b+yy[nb:]@c)+99*gap==rhs<0
def read(p):return json.loads(zlib.decompress(base64.b64decode(Path(p).read_bytes())))
if __name__=='__main__':
 B=ss.make34((4,0,0,0,0,30),True);ids=[i-41275 for i in read(Path(sys.argv[4])/'signed.b64')if i>=41275];assert(len(B),len(ids))==(45031,3302)
 rr={}
 for i in ids:
  tr={}
  for ts in pairtypes(B[i]):
   r,s,up=cleanpair(B[i],ts)
   if up:tr[ts]=(r,s,up)
  if tr:rr[i]=tr
 keys=sorted(rr);assert (len(keys),sum(map(len,rr.values())))==(179,232)
 print('PASS unrestricted D: 45031 -> 3302 scalar -> 179 signed boards / 232 exact root-type cases')
 Q=tuple(range(0,179,45));parts=[int(sys.argv[5])]if len(sys.argv)>5 else Q
 for st in parts:
  assert st in Q;P=read(Path(__file__).parent/f'prices{st}.b64');batch=keys[st:st+45];assert set(map(int,P))==set(batch)
  vals=Counter()
  for i in batch:
   D0=B[i];w=P[str(i)];need=set()
   for ts,(r,s,up)in rr[i].items():
    key=''.join(str(a)+str(b)for a,b in ts);assert key not in need;need.add(key);price=w[key]
    r=rrcompress(r,D0);s=rrcompress(s,D0);mat=M3(D0,ts);m=rootmask(mat,(r,s,up,),(0,0))if mat is not None else None
    assert price==0 or type(price)is list
    strict(m,price);vals['direct_empty' if price==0 else 'direct_price']+=1
   assert need==set(w)
  print('PASS subset',st,dict(sorted(vals.items())),flush=True)

  assert (vals['direct_price'],vals['direct_empty'])=={0:(60,0),45:(64,0),90:(50,0),135:(56,2)}[st]
