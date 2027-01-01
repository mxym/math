from itertools import combinations,product
from functools import cache
import numpy as np,json,sys
from pathlib import Path
@cache
def static():
 e={0:39}
 e.update({1<<i:4 for i in range(6)})
 for i,j in combinations(range(6),2):e[(1<<i)|(1<<j)]=1+int((i-j)%6==3)
 r=[];wm=[];EC=[]; masks=[]
 def color(m):
  if m==0:return (0,0)
  if m.bit_count()==2:return (-1,-1)
  return (0,-1) if (m.bit_length()-1)%2 else (-1,0)
 for m,v in e.items():
  for w in product(*[(0,1,2,3)if i==0 else (0,) if m>>i&1 else (0,1,2)for i in range(6)]):
   a=m|sum(k<<(6+2*i)for i,k in enumerate(w));masks.append(a);r.append(m);wm.append(color(m))
   EC.append(list(e).index(m))
 A=np.asarray(masks,dtype=np.int64);BV=np.array([[((m>>i)&1)for i in range(18)]for m in masks],dtype=np.int8)
 return e,np.array(r),np.array(wm),np.array(EC),A,BV
def state(g):
 e,r,wm,EC,A,BV=static();Y=np.array([(1,0)if i%2==0 else(0,1)for i in range(6)]+[(0,-1)if i%2==0 else(-1,0)for i in range(6)for _ in range(2)],dtype=np.int8)
 ad=((np.array(g)[:,None]>>np.arange(18))&1).astype(np.int8);keep=np.all(BV@ad+BV<=2,axis=1)
 T=np.zeros((18,5),dtype=np.int8)
 for i in range(1,6):T[[i,6+2*i,7+2*i],i-1]=1
 sg=np.array([(-1)**i for i in range(1,6)]);W=Y[:,0]-Y[:,1]
 Z=3*T-ad@T-W[:,None]*sg;ext=-BV@T-(wm[:,0]-wm[:,1])[:,None]*sg
 F56=[]
 for i in range(5):
  z=Z[:,i];y=ext[:,i];p=np.where(z==1)[0];assert len(p)>=1 and (-2 not in z) and not ad[np.ix_(p,p)].sum()
  # Each good translate is independent genuine or a single negative double whose two positives meet that double; no negative neighbor of a double.
  keep&=(y>=-2)&(y<=1)
  keep&=(y!=1) | ((len(p)<3)&(BV[:,p].sum(axis=1)==0))
  keep&=(y!=-2) | ((len(p)<=2)&(BV[:,p].sum(axis=1)==len(p))&(BV[:,z<0].sum(axis=1)==0))
 for a in range(6,18):
  own=(a-6)//2;side=1-own%2;P=np.where(Y[:6,side]==1)[0]
  neg=wm[:,side]==-1;req=2-(ad@ad)[a,P]-ad[a,P]
  if min(req)<0:return None
  nleft=2-ad[a,Y[:,side]==-1].sum()
  assert nleft==(1 if own else 2)
  # Every common neighbor of leaf a and P not yet paid must be external negative in that field: all zeros neighboring P are named.
  profiles=[u for u in e if (wm[np.where(r==u)[0][0],side]==-1)]
  counts=[0]*len(profiles);K=[]
  for j in range(len(profiles)):
   for k in (range(j,len(profiles))if nleft==2 else [None]):
    if k==j and e[profiles[j]]<2:continue
    xs=[profiles[j]]+([]if k is None else[profiles[k]])
    if all(sum(m>>x&1 for m in xs)==v for x,v in zip(P,req)):
     K.append(xs)
  if not K:return None
  allowed=set(sum(K,[]))
  keep&=~((BV[:,a]==1)&neg&(~np.isin(r,list(allowed))))
  for m in allowed:
   if all(xs.count(m)==e[m]for xs in K):keep&=(r!=m)|(BV[:,a]==1)
 v=BV[keep];co=wm[keep];ex=ext[keep];ind=EC[keep];AA=A[keep];rhs=[];rows=[]
 def push(b,t):rhs.append(int(b));rows.append(np.asarray(t,dtype=np.int8))
 for i,q in enumerate(e.values()):push(q,ind==i)
 for i in range(18):push(14-ad[i].sum(),v[:,i])
 C=ad@ad
 for i,j in combinations(range(18),2):push(2-ad[i,j]-C[i,j],v[:,i]*v[:,j])
 for j in range(2):
  d=-4*Y[:,j]-6-ad@Y[:,j]
  for i in range(18):push(d[i],co[:,j]*v[:,i])
 for j in range(5):
  z=Z[:,j];y=ex[:,j];d=-6-4*z-ad@z
  push(3-sum((z==1)|(z==-2)),(y==1)|(y==-2))
  for i in range(18):push(d[i],y*v[:,i])
  # extra exact mass of the eigenfield; since 3(1+(-2))? use whole field sum -33, norm39.
  push(-33-z.sum(),y)
  push(39-z@z,y*y)
 return np.array(rhs,dtype=np.int32),np.array(rows,dtype=np.int8),((ind,co,AA),(Y,Z,ad))

from functools import lru_cache
from scipy.sparse import csr_matrix
C=lambda r:(0,0)if not r else(-1,-1)if r.bit_count()==2 else (0,-1)if (r.bit_length()-1)%2 else(-1,0)
def prop(S):
 b,A,((ind,co,AA),(Y,Z,ad))=S
 e,r,wm,EC,masks,BV=static(); ind=ind.astype(int)
 ts=[(1<<j)|(3<<(6+2*j))for j in range(1,6)]
 zz=np.array([[-(int(m)&t).bit_count()-(int(v[0])-int(v[1]))*(-1)**(j+1)for j,t in enumerate(ts)]for m,v in zip(AA,co)],dtype=np.int16)
 # Exact integer multiplicity bounds from all signed equations and the one-double limits. Use Jacobi bounds in each sweep.
 U=(zz==-2).T.astype(np.int16);a=np.vstack((A,U)).astype(np.int32);rhs=np.concatenate((b,1-np.sum(Z==-2,axis=0))).astype(np.int64)
 ap=csr_matrix(np.maximum(0,a));an=csr_matrix(np.maximum(0,-a));rr,cc=a.nonzero(); k=a[rr,cc].astype(np.int64)
 lo=np.zeros(a.shape[1],np.int64);hi=np.array([list(e.values())[i] for i in ind],np.int64)
 for step in range(100):
  mn=ap@lo-an@hi;mx=ap@hi-an@lo
  if any(rhs<mn) or any(rhs[:len(b)]>mx[:len(b)]):return None
  dn=rhs-mn;up=mx-rhs;up[len(b):]=10**6
  d1=dn[rr]//abs(k);d2=up[rr]//abs(k)
  floor=np.where(k>0,hi[cc]-d2,hi[cc]-d1)
  ceil=np.where(k>0,lo[cc]+d1,lo[cc]+d2)
  nl=lo.copy();nh=hi.copy();np.maximum.at(nl,cc,floor);np.minimum.at(nh,cc,ceil)
  if np.any(nl>nh):return None
  if np.all(nl==lo) and np.all(nh==hi):break
  lo,hi=nl,nh
 ix=hi>0
 return ind[ix],AA[ix],zz[ix],hi[ix],lo[ix]

def start(g):
 S=state(g);ind,ma,zz,hi,lo=prop(S);e=dict(static()[0]);Y=S[2][1][0];return list(g),[int(m)for m in ma],e,Y.tolist()
def grid(S):
 g,ms,e,Y=S;n=len(g);ad=((np.array(g,dtype=np.int64)[:,None]>>np.arange(n))&1).astype(np.int16)
 ms=np.asarray(ms,dtype=np.int64);v=((ms[:,None]>>np.arange(n))&1).astype(np.int16);r=ms&63
 Y=np.array(Y,dtype=np.int16);sg=np.array([-1,1,-1,1,-1]);T=np.zeros((n,5),dtype=np.int16)
 for i in range(1,6):T[[i,6+2*i,7+2*i],i-1]=1
 Z=3*T-ad@T-(Y[:,0]-Y[:,1])[:,None]*sg
 z=-v@T
 co=np.array([C(int(a))for a in r],dtype=np.int16).reshape((-1,2));z-=(co[:,0]-co[:,1])[:,None]*sg
 if (Z>1).any()or (Z<-2).any():return None
 keep=(np.all(v@ad+v<=2,axis=1)&np.all(z<=1,axis=1)&np.all(z>=-2,axis=1))
 for j in range(5):
  p=np.where(Z[:,j]==1)[0];d=np.where(Z[:,j]==-2)[0];neg=np.where(Z[:,j]<0)[0]
  if len(p)+len(d)>3 or len(d)>1 or ad[np.ix_(p,p)].any():return None
  if len(d) and (not np.all(ad[np.ix_(d,p)]==1) or np.any(ad[np.ix_(d,neg)])):return None
  keep&=(z[:,j]!=1)|((len(p)+len(d)<3)&(v[:,p].sum(axis=1)==0)&(v[:,d].sum(axis=1)==len(d)))
  keep&=(z[:,j]!=-2)|((len(p)<3)&(len(d)==0)&(v[:,p].sum(axis=1)==len(p))&(v[:,neg].sum(axis=1)==0))
  keep&=(z[:,j]>=0)|(v[:,d].sum(axis=1)==0)
 ms,v,r,co,z=ms[keep],v[keep],r[keep],co[keep],z[keep]
 L=[];b=[]
 def eq(a,row):b.append(a);L.append(row)
 for a,k in e.items():eq(k,r==a)
 for j in range(n):eq(14-ad[j].sum(),v[:,j])
 q=ad@ad
 for i,j in combinations(range(n),2):eq(2-ad[i,j]-q[i,j],v[:,i]*v[:,j])
 for j in range(2):
  ds=-6-4*Y[:,j]-ad@Y[:,j]
  for i in range(n):eq(ds[i],v[:,i]*co[:,j])
 for j in range(5):
  ds=-6-4*Z[:,j]-ad@Z[:,j]
  for i in range(n):eq(ds[i],v[:,i]*z[:,j])
  eq(3-np.sum((Z[:,j]==1)|(Z[:,j]==-2)),(z[:,j]==1)|(z[:,j]==-2));eq(-33-Z[:,j].sum(),z[:,j]);eq(39-Z[:,j]@Z[:,j],z[:,j]*z[:,j])
 ne=len(b)
 for j in range(5):eq(1-np.sum(Z[:,j]==-2),z[:,j]==-2)
 if len(ms)==0:return None
 A=np.array(L,dtype=np.int32);b=np.array(b,dtype=np.int64)
 # finite-interval pruning; square, inequalities, '+/–2' coefficients are NOT treated as unit weights.
 ap=csr_matrix(np.maximum(0,A));an=csr_matrix(np.maximum(0,-A));rr,cc=A.nonzero();k=A[rr,cc]
 low=np.zeros(len(ms),dtype=np.int64);hi=np.array([e[int(a)]for a in r],dtype=np.int64)
 for _ in range(30):
  u=ap@low-an@hi;w=ap@hi-an@low
  if np.any(u>b)or np.any(w[:ne]<b[:ne]):return None
  y=b-u;f=w-b;f[ne:]=1000000
  t=y[rr]//np.abs(k);d=f[rr]//np.abs(k)
  l=low.copy();h=hi.copy()
  np.maximum.at(l,cc,hi[cc]-np.where(k>0,d,t));np.minimum.at(h,cc,low[cc]+np.where(k>0,t,d))
  if np.any(l>h):return None
  if np.array_equal(l,low)and np.array_equal(h,hi):break
  low,hi=l,h
 ix=hi>0
 return ms[ix].tolist(),b,A[:,ix],ne

@lru_cache(None)
def basis(cs):
 a=np.array(list(product(range(-2,3),repeat=7)),dtype=np.int16);q=3*a.sum(axis=1);h=(q+4)//9;q=q-9*h
 a=np.column_stack((a,h));G=np.array(cs,dtype=np.int16).reshape(8,8)
 n=np.sum((a@G)*a,axis=1,dtype=np.int32)
 keep=((q==3)&(n==39))|((q==0)&np.isin(n,[28,42]))
 # Discard the zero vector and fix neutral sign canonically; completeness not required. Higher coefficients can only add restrictions.
 a,n,q=a[keep],n[keep],q[keep];d={};groups={}
 for c,t,k in zip(a,n,q):
  v=tuple(int(x)for x in c)
  if k==0 and next(x for x in v if x)!=abs(next(x for x in v if x)):continue
  d.setdefault((int(k),int(t)),[]).append(v)
 return d
def fields(S,ms):
 g,_,e,Y=S;n=len(g);G=np.zeros((8,8),dtype=np.int16);G[:2,:2]=[[39,18],[18,39]];G[7,:7]=-33;G[:7,7]=-33;G[7,7]=99
 ts=[(1<<i)|(3<<(6+2*i))for i in range(1,6)]
 for k,i in enumerate(range(1,6),2):
  G[0,k]=G[k,0]=4 if i%2 else 25;G[1,k]=G[k,1]=29-G[k,0];G[k,k]=39
 for a,b in combinations(range(5),2):
  s=sum((g[v]&ts[b]).bit_count()for v in range(n)if ts[a]>>v&1)
  G[a+2,b+2]=G[b+2,a+2]=18-7*s
 B0=np.array([[*y,*[3*(t>>v&1)-(g[v]&t).bit_count()for t in ts],1]for v,y in enumerate(Y)],dtype=np.int16)
 B1=np.array([[*C(m&63),*[-(m&t).bit_count()for t in ts],1]for m in ms],dtype=np.int16)
 sp=basis(tuple(G.flatten()));out=[]
 for typ,cs in sp.items():
  V0=B0@np.array(cs,dtype=np.int16).T;V1=B1@np.array(cs,dtype=np.int16).T
  for j,c in enumerate(cs):out.append((typ,c,V0[:,j],V1[:,j]))
 return out
def span(S,use=0):
 X=grid(S)
 if X is None:return None
 ms,b,A,ne=X;n=len(S[0]);out=fields(S,ms);ad=((np.array(S[0])[:,None]>>np.arange(n))&1);v=((np.array(ms)[:,None]>>np.arange(n))&1)
 # Return syndrome, type/name for useful nontrivial empty shell or disallowed double/triangle.
 keep=np.ones(len(ms),bool);eqs=[];eqb=[];ubs=[];ubb=[]
 def eq(t,y):eqb.append(int(t));eqs.append(y)
 def up(t,y):ubb.append(int(t));ubs.append(y)
 for typ,c,x,y in out:
  k,t=typ;p=np.where(x==1)[0];d=np.where(x==-2)[0]
  if k==3:
   if min(x)<-2 or max(x)>1 or len(p)+len(d)>3 or len(d)>1:return '339',c
   ed=int(np.triu(ad[np.ix_(p,p)],1).sum())
   if ed and (len(d) or (len(p)==3 and ed!=3)):return '339pos',c
   if (len(d)and not ad[np.ix_(d,p)].all())or ad[np.ix_(d,np.where(x<0)[0])].any():return '339dbl',c
   keep&=(y<=1)&(y>=-2)
   keep&=(y!=1)|((len(p)+len(d)<3)&(v[:,d].sum(1)==len(d)))
   if ed:keep&=(y!=1)|(v[:,p].sum(1)==len(p));keep&=y!=-2
   if len(p)>=2 and not ed:keep&=(y!=1)|(v[:,p].sum(1)==0)
   if len(d):keep&=(y!=1)|(v[:,p].sum(1)==0)
   if d.size:keep&=(y>=0)|(v[:,d].sum(1)==0)
   keep&=(y!=-2)|((not len(d))&(len(p)<=2)&(v[:,p].sum(1)==len(p))&(v[:,x<0].sum(1)==0))
   eq(3-len(p)-len(d),(y==1)|(y==-2));up(1-len(d),y==-2)
  elif t==28:
   if max(abs(x))>1:return '028dbl',c
   keep&=np.abs(y)<=1
   eq(14-np.sum(x==1),y==1);eq(14-np.sum(x==-1),y==-1)
  else:
   if max(abs(x))>3:return '042quad',c
   keep&=np.abs(y)<=3
   if np.any(abs(x)==3):
    if np.any(abs(x)==2) or np.sum(x==3)>1 or np.sum(x==-3)>1:return '042literal',c
    keep&=np.abs(y)!=2
    if any(np.sum(x==z)>h for z,h in ((1,12),(-1,12))):return '042litcount',c
    for z,h in ((3,1),(-3,1),(1,12),(-1,12)):eq(h-np.sum(x==z),y==z)
   if np.any(abs(x)==2):keep&=np.abs(y)<=2
   for sign in (1,-1):
    idx=np.where(x==2*sign)[0]
    if len(idx)>3 or ad[np.ix_(idx,idx)].any():return '042dbl',c
    if len(idx):
     keep&=(y!=2*sign)|((len(idx)<3)&(v[:,idx].sum(1)==0));up(3-len(idx),y==2*sign)
  eq(t-int(x@x),y*y)
 if not any(keep):return 'empty',()
 an=np.vstack([A[:ne],np.array(eqs,dtype=np.int64),A[ne:],np.array(ubs,dtype=np.int64)])
 bn=np.r_[b[:ne],eqb,b[ne:],ubb];nd=ne+len(eqb)
 return [m for m,b in zip(ms,keep) if b],bn,an[:,keep],nd
