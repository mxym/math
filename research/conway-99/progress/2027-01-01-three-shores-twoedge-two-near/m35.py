from collections import Counter,defaultdict,deque
from functools import lru_cache
from itertools import combinations
import numpy as np,sys,json
from pathlib import Path

from scipy.sparse import hstack,vstack,csr_matrix,eye

def bal(s,n):
 if n==0:return 0 if not s else 1000000
 a,r=divmod(s,n);return (n-r)*a*a+r*(a+1)*(a+1)
def check(w,N,c,A): # q>=0, field square c. Computes exact minimal missing contribution in each actual row neighborhood partition.
 q=1;ns=99-len(w);tot=-11-int(w.sum());left=c-int(w@w);W=-4*w-2-A@w;m=14-A.sum(axis=1)
 if left<bal(tot,ns):return False
 return all(bal(int(z),int(k))+bal(tot-int(z),ns-int(k))<=left for z,k in zip(W,m))
def stat(A,w,lim=18):
 T=3*np.eye(35,dtype=np.int32)-A;zero=tuple(w);seen={zero:(37,np.zeros(35,dtype=np.int16))};Q=deque([zero]);g=[]
 while Q:
  o=Q.popleft();n,al=seen[o];z=np.array(o,dtype=np.int32)
  if not check(z,35,n,A) or n<21:return None
  if n==37:
   for sg in (-1,1):
    p=np.maximum(sg*z-1,0)
    if p.sum()>2 or p@A@p:return None
  if n==23 and (min(z)<-1 or max(z)>2 or (z==2).sum()>1):return None
  g.append((z,n,al.copy()))
  if len(seen)>=lim:continue
  for i,j in zip(*np.where(z[:,None]-z[None,:]>=3+A)):
   h=n+14*(3+int(A[i,j])+int(z[j]-z[i]));y=z-T[i]+T[j];k=tuple(y)
   if k not in seen:
    dr=al.copy();dr[i]-=1;dr[j]+=1;seen[k]=(h,dr);Q.append(k)
    if len(seen)>=lim:break
 return g
from schur35 import exact_psd as psd
def get(A,ort=18,usep=True,canonical=True,retrows=False):
 D=np.array([21,22,30,31,32,33,34]);B=[23,24,25];L=[26,27,28,29];A=np.asarray(A,dtype=np.int16);M=2+12*np.eye(35,dtype=int)-A-A@A
 assert M.min()>=0
 nmask=sum(1<<int(i) for i in np.flatnonzero(A[21]));ia=A[:,:21]@np.array([1<<i for i in range(21)]);used=set(ia[L]);cm=1|1<<7|1<<14;near=sum(1<<j for j in range(21) if 1<=j%7<=4)
 cells={sum(1<<int(i) for i in p):z for z,p in enumerate((p for p in combinations(np.flatnonzero(A[21]),2) if M[p]>0))}
 assert len(cells)==64
 td=A[:,D].sum(axis=1);k=A[:,[j for j in range(21) if near>>j&1]].sum(axis=1);ct=A[:,[0,7,14]].sum(axis=1);w=np.zeros(35,dtype=int);w[np.array([5,6,12,13,19,20])]=-1;w[D]=3+td[D]-k[D];w[B]=td[B]-2;w[L]=2+td[L]-k[L]-2*ct[L]
 fields=stat(A,w,ort)
 if fields is None:return None,'fields'
 root=[0]+[(1<<i)|(1<<j)|(1<<k) for i in range(7) for j in range(7,14) for k in range(14,21) if (i==0)+(j==7)+(k==14)<=1]
 ds=[22,30,31,32,33,34];rr=[];cellsID=[];zs=[];bl=[]
 for v in root:
  if v in used:continue
  pos=[j for j in range(21) if v>>j&1]
  if any(not M[i,j] for i,j in combinations(pos,2)):continue
  for m in range(64):
   t=m.bit_count()
   if t>3+(not v):continue
   qq=v|sum(1<<ds[j] for j in range(6) if m>>j&1);a=qq&nmask;k=2-a.bit_count()
   if k<0:continue
   for x in combinations(range(23,30),k):
    h=sum(1<<j for j in x)
    if h&(7<<23) and (h&(7<<23)).bit_count()>t+(v!=0)+(cm&v).bit_count():continue
    if a|h not in cells:continue
    rr.append(qq|h);cellsID.append(cells[a|h]);zs.append(t-2 if not v else 2+t-(v&near).bit_count()-2*(v&cm).bit_count());bl.append(not v)
 if not rr:return None,'outer'
 vv=np.array(rr,dtype=np.int64);V=((vv[:,None]>>np.arange(35))&1).astype(np.int16);alive=np.min(2-V-V@A,axis=1)>=0
 for i,j in zip(*np.where(np.triu(M==0,k=1))):alive&=(V[:,i]*V[:,j]==0)
 zs=np.array(zs);bl=np.array(bl,dtype=bool);cellsID=np.array(cellsID)
 v=V[alive];zs=zs[alive];bl=bl[alive];cellsID=cellsID[alive];vv=vv[alive];live=np.ones(len(v),dtype=bool)
 if usep:
  for I,J,K in [(27,-9,1),(44,11,-2)]:
   p=psd(I*np.eye(35,dtype=int)+J*A+K, K+J*v)
   if p is None:return None,'G'
   live&=p
 extra=[];ids=[]
 for fi,(wz,n,al) in enumerate(fields):
  vs=zs-v@al
  if n==37:
   for sign in (-1,1):
    p=np.maximum(0,sign*wz-1);budget=2-int(p.sum());q=np.maximum(0,sign*vs-1)
    live&=(q<=budget)&((q==0)|((v@p)==0))
    extra.append((q,budget));ids.append("f%d:%d"%(fi,sign))
  elif n==23:
   live&=(vs<=2)&(vs>=-1);extra.append(((vs==2).astype(int),1-int((wz==2).sum())));ids.append("p%d"%fi)
  # exact conditional integer minimum on missing neighborhood and its complement for prospective vertex.
  sqmissing=n-int(wz@wz);extraSum=-11-int(wz.sum());ts=v.sum(axis=1);tsw=v@wz;part=-4*vs-2-tsw
  for a,b,c,d in set(zip(vs.tolist(),ts.tolist(),tsw.tolist(),part.tolist())):
   m1=14-b;m2=63-m1
   if m1<0 or bal(d,m1)+bal(extraSum-a-d,m2)+a*a>sqmissing:live&=~((vs==a)&(ts==b)&(tsw==c))
 v=v[live];vv=vv[live];bl=bl[live];cellsID=cellsID[live]
 if retrows:return (v,vv,bl,cellsID,w),None
 if len(set(cellsID))<64:return None,'missing-cell'
 ii,jj=np.triu_indices(35);iv=M[ii,jj]>0;ii,jj=ii[iv],jj[iv];rhs=M[ii,jj];eq=[csr_matrix((v[:,ii]*v[:,jj]).T)]
 eq.extend([csr_matrix(bl.astype(int)[None,:]),csr_matrix(v.T*bl),csr_matrix((np.ones(len(v),int),(cellsID,np.arange(len(v)))),shape=(64,len(v)))])
 # signed population implies exact B-neighbor counts, separately for every named point
 need=np.zeros(35,dtype=int);need[D]=2+td[D];need[B]=td[B];need[L]=1+ct[L]+td[L];need-=A[:,B].sum(axis=1)
 if min(need)<0:return None,'blind'
 rhs=np.r_[rhs,8,need,np.ones(64,int)]
 b=[1]*len(v);ex=[];bud=[];ub=[]
 ri=vv[~bl]&((1<<21)-1);keys,cts=np.unique(ri,return_counts=True)
 tags=[]
 for t in (sorted(r for r in root if r) if canonical else keys[cts>1]):tags.append("r%d"%int(t));ex.append(csr_matrix(((vv&((1<<21)-1))==t).astype(int)[None,:]));bud.append(1);ub.append(1)
 sk=set()
 for (q,buf),tag in zip(extra,ids):
  vals=q[live];ky=(vals.tobytes(),buf)
  if not canonical and (not vals.any() or ky in sk):continue
  tags.append(tag)
  sk.add(ky);ex.append(csr_matrix(vals[None,:]));bud.append(buf);ub.append(buf)
 G=vstack(eq,format='csr')
 if ex:G=vstack([hstack([G,csr_matrix((G.shape[0],len(ex)))]),hstack([vstack(ex),eye(len(ex))])],format='csr')
 return (G,np.r_[rhs,bud],np.r_[b,ub]),(len(rhs),tags)
def read():
 for l in open('r2-35.list'):
  v=l.split()
  if v[0]!='K':i=int(v[0]);j=0;continue
  w=np.array(list(map(int,v[1:])),dtype=np.int64);yield i,j,((w[:,None]>>np.arange(35))&1).astype(np.int16);j+=1
