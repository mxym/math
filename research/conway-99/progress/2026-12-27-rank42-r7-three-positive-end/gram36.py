import numpy as np,itertools as I
from functools import cache
from collections import Counter,defaultdict
def adj3(T):
 a,f,e=map(int,T[0]);_,b,d=map(int,T[1]);_,_,c=map(int,T[2])
 return np.array([[b*c-d*d,e*d-f*c,f*d-b*e],[e*d-f*c,a*c-e*e,e*f-a*d],[f*d-b*e,e*f-a*d,a*b-f*f]],dtype=np.int64)
@cache
def unit_tv(d):
 return np.array([x for x in I.product(range(-1,2),repeat=d)if x>(0,)*d],np.int64)
def proj_mat(R):
 d=len(R);tv=unit_tv(d)
 ns=np.sum((tv@R)*tv,axis=1)
 if np.any(ns<R[0,0])or np.any(ns==24):return False
 u=tv[ns==22]
 if len(u):
  G=u@R@u.T
  m=np.abs(G-np.diag(np.diag(G)))
  if np.any((m==6)|(m==7)|(m>9)):return False
 # On 36 sites two signed-unit 032s may complement disjoint four-sets.
 u22=tv[ns==22];u26=tv[ns==26]
 if len(u22)and len(u26):
  a=np.abs(u22@R@u26.T)
  if np.any((a>=8)&(a<=11)):return False
 if len(u26)>1:
  a=np.abs(u26@R@u26.T);np.fill_diagonal(a,0)
  if np.any((a>=10)&(a<=13)):return False
 return True
def prefix3(D):
 for a in range(22,64,2):
  if a==24:continue
  if 3**10*a**5>4**10*D:break
  for f in range(a//2+1):
   for b in range(a,100,2):
    B=a*b-f*f
    if 3**6*B**4>4**6*a**3*D:break
    if b==24 or B%7 not in (0,1,2,4):continue
    for e in range(a//2+1):
     for d in range((2*f*e-B)//(2*a)-1,(2*f*e+B)//(2*a)+2):
      v=a*d-f*e
      if 2*abs(v)>B:continue
      for c in range(a,160,2):
       td=B*c-a*d*d-b*e*e+2*f*e*d
       if td<=0 or 4*a*td<3*B*B:continue
       if 27*td**3>64*B**2*D:break
       if c==24 or td%7:continue
       if any(t%7 not in (0,1,2,4)for t in [a*c-e*e,b*c-d*d]):continue
       T=np.array([[a,f,e],[f,b,d],[e,d,c]],np.int64)
       if proj_mat(T):yield T,td
from math import isqrt
def e4(T,td,D):
 a,f,e=map(int,T[0]);_,b,d=map(int,T[1]);_,_,c=map(int,T[2]);B=a*b-f*f;ad=adj3(T);v=a*d-f*e
 raws=[]
 for g in range(a//2+1):
  for h in range((2*f*g-B)//(2*a)-1,(2*f*g+B)//(2*a)+2):
   w=a*h-f*g
   if 2*abs(w)>B:continue
   z=B*e*g+v*w
   for j in range((2*z-a*td)//(2*a*B)-1,(2*z+a*td)//(2*a*B)+2):
    if 2*abs(a*B*j-z)<=a*td:raws.append((g,h,j))
 R=np.array(raws,np.int64);AR=R@ad;ok=np.all(AR%7==0,axis=1)
 R=R[ok];AR=AR[ok];CC=np.sum(AR*R,axis=1);D4max=isqrt(4*td*D//3)
 for di in range(a,120,2):
  if di==24:continue
  D4=td*di-CC;mask=(4*B*D4>=3*td**2)&(D4<=D4max)&(D4%49==0)
  if np.all(D4>D4max):break
  V=np.empty((4,4),np.int64);V[:3,:3]=T;V[3,3]=di
  for i in range(3):mask &= np.isin((T[i,i]*di-R[:,i]**2)%7,(0,1,2,4))
  for i,j in I.combinations(range(3),2):
   a1=int(T[i,i]);b1=int(T[j,j]);c1=int(T[i,j]);si=R[:,i];sj=R[:,j]
   mask &= ((a1*b1-c1*c1)*di-a1*sj*sj-b1*si*si+2*c1*si*sj)%7==0
  for r,det4 in zip(R[mask],D4[mask]):
   V[:3,3]=V[3,:3]=r
   if proj_mat(V):yield V.copy(),int(det4)

def minor_rank_p(G):
 n=len(G);A=[list(map(lambda v:int(v)%7,r))for r in G];p=0;cols=[]
 for k in range(n):
  ix=next((i for i in range(p,n)if A[i][k]),None)
  if ix is None:continue
  A[p],A[ix]=A[ix],A[p];q=pow(A[p][k],-1,7);A[p]=[x*q%7 for x in A[p]]
  for i in range(n):
   if i!=p:
    e=A[i][k];A[i]=[(x-e*y)%7 for x,y in zip(A[i],A[p])]
  cols.append(k);p+=1
 return cols
def extend5(G,td,d4,Dmax,restrict=None):
 T=G[:3,:3];ad=adj3(T);cg=G[3,:3];v0=ad@cg
 a,f,e=map(int,G[0,:3]);_,b,d=map(int,G[1,:3]);B=a*b-f*f;v=a*d-e*f
 I0=minor_rank_p(G);assert len(I0)<=2
 MC=G[:,I0].T%7
 C=np.array(list(I.product(range(7),repeat=len(I0))),dtype=int)
 K=(C@MC)%7 if len(I0) else np.zeros((1,4),dtype=int)
 rr=[]
 for row in K:
  g0,h0,j0,k0=map(int,row)
  for g in range(g0,a//2+1,7):
   hmin=-((B-2*f*g)//(2*a));hmax=(2*f*g+B)//(2*a)
   for h in range(hmin+(h0-hmin)%7,hmax+1,7):
    w=a*h-f*g;z=B*e*g+v*w
    jmin=-((a*td-2*z)//(2*a*B));jmax=(2*z+a*td)//(2*a*B)
    for j in range(jmin+(j0-jmin)%7,jmax+1,7):
     off=int(v0[0])*g+int(v0[1])*h+int(v0[2])*j
     kmin=-((d4-2*off)//(2*td));kmax=(2*off+d4)//(2*td)
     for k in range(kmin+(k0-kmin)%7,kmax+1,7):rr.append((g,h,j,k))
 if not rr:return
 R=np.array(rr,np.int64)
 # adj(G) via Schur complement. Top block=(det G * adj(T)+uu^T)/dt.
 A=np.empty((4,4),np.int64);A[:3,:3]=(d4*ad+np.outer(v0,v0))//td;A[3,3]=td;A[:3,3]=A[3,:3]=-v0
 CC=np.sum((R@A)*R,axis=1)
 F=np.empty((5,5),np.int64);F[:4,:4]=G
 for y in range(a,150,2):
  if y==24:continue
  d5=y*d4-CC
  if np.all(d5>Dmax):break
  mask=(4*td*d5>=3*d4*d4)&(d5<=Dmax)&(d5%686==0)
  if restrict is not None:mask&=np.isin(d5,restrict)
  if not np.any(mask):continue
  F[4,4]=y
  for r,d5i in zip(R[mask],d5[mask]):
   F[4,:4]=F[:4,4]=r
   if len(minor_rank_p(F))>2:continue
   if any((G[i,i]*y-r[i]*r[i])%7 not in (0,1,2,4)for i in range(4)):continue
   if proj_mat(F): yield F.copy(),int(d5i)

wide_screen=proj_mat
def graph_proj(g):
 if not wide_screen(g):return False
 v=unit_tv(len(g));ns=np.sum((v@g)*v,axis=1);w=v[ns==28]
 if len(w)>1 and np.any(abs(w@g@w.T)==14):return False
 return True
proj_mat=graph_proj
qs=np.triu_indices(5);JJ=np.array(list(I.product((1,-1),repeat=4)),np.int64);JJ=np.column_stack((np.ones(len(JJ),int),JJ));Dsign=JJ[:,qs[0]]*JJ[:,qs[1]]
def keys(G):
 ds=np.diag(G);pats=[]
 for j in I.permutations(range(5)):
  if tuple(ds[list(j)])!=tuple(sorted(ds)):continue
  pats.append(G[np.ix_(j,j)][qs])
 K=(np.array(pats)[:,None,:]*Dsign[None,:,:]).reshape(-1,15)
 # exact lex ordering natural elements small; bytes after +100
 return min(bytes(x) for x in (K+100).astype(np.uint8))
def unpack(r):
 g=np.zeros((5,5),np.int64);g[qs]=r;g+=g.T.copy();g[np.diag_indices(5)]//=2;return g
def symdet(G):
 if len(G)==0:return 1
 return sum((-1)**j*int(G[0,j])*symdet(np.delete(G[1:],j,axis=1))for j in range(len(G)))
Z=np.array([x for x in I.product(range(-2,3),repeat=5)if x>(0,)*5],np.int64)
pq=np.triu_indices(5);sgn=np.sign
def gdata(g):
 D=symdet(g);gram=g[pq];A=np.array([[(-1)**(i+j)*symdet(np.delete(np.delete(g,j,axis=0),i,axis=1))for j in range(5)]for i in range(5)],np.int64);assert np.array_equal(g@A,D*np.eye(5,dtype=int))
 vns=np.sum((Z@g)*Z,axis=1);vs=Z[vns<=78];ns=vns[vns<=78]
 bounds=np.where(np.isin(ns,(22,26,30,32)),1,ns//14)
 bounds0=np.where(np.isin(np.diag(g),(22,26,30,32)),1,np.diag(g)//14)
 rows=np.array([r for r in I.product(*[range(-int(j),int(j)+1)for j in bounds0])if r>(0,)*5],np.int64)
 rows=rows[np.sum((rows@A)*rows,axis=1)*9<=4*D]
 X=rows@vs.T;rows=rows[np.all(np.abs(X)<=bounds,axis=1)]
 Z22=vs[ns==22];F=Z22@g@Z22.T
 hi=[(i,j,int(np.sign(F[i,j])),abs(int(F[i,j])))for i,j in I.combinations(range(len(Z22)),2)if abs(int(F[i,j]))>=8]
 YY=rows@Z22.T
 if hi:
  # dot9 no opposite; dot8 at most one opposite; exact intersections from support count.
  rows=rows[np.all(np.column_stack([YY[:,i]*YY[:,j]*s>=0 for i,j,s,jv in hi if jv==9]or [np.ones(len(rows),bool)]),axis=1)]
 M=(rows[:,pq[0]]*rows[:,pq[1]]).T
 return D,A,rows,M,vs,ns,Z22,hi

def row36(G):
 g=np.array(G,dtype=np.int64);D,A,R,M,V,N,Z22,hi=gdata(g)
 R=np.vstack((R,np.zeros((1,5),dtype=int)))
 ma=50;ls=[isqrt(ma*int(A[i,i])//D)for i in range(5)]
 z=np.array([u for u in I.product(*(range(-k,k+1)for k in ls))if u>(0,)*5],int)
 ns=np.sum((z@g)*z,axis=1);z=z[ns<=ma];ns=ns[ns<=ma]
 Z28=z[ns==28];F22=z[ns==22]
 if len(Z28)>1 and np.any(abs(Z28@g@Z28.T)==14):return None
 mask=np.sum(np.abs(R@Z28.T)==2,axis=1)<=1
 mask &=np.all(np.abs(R@z.T)<=np.where(np.isin(ns,(22,26,30,32)),1,ns//14),axis=1)
 R=R[mask];Y=R@Z22.T;rhs=list(g[pq])+[36];eq=np.vstack([(R[:,pq[0]]*R[:,pq[1]]).T,np.ones(len(R),int)])
 GG=R@Z28.T;ub=[(np.abs(GG[:,i])==2).astype(int)for i in range(len(Z28))];bb=[1]*len(Z28)
 for h in list(I.product(range(2),repeat=5))[1:]:
  e=(R@h)%2;ub.append(-e);bb.append(-8)
 return R,eq,np.array(rhs),np.array(ub),np.array(bb)

import json,zlib,base64
FARK=json.loads(zlib.decompress(base64.b64decode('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')))[1]
def proof():
 cap=2253509;seen=set();used=set();n4=n5=cols=0;minmargin=10**20
 T=list(prefix3(cap))
 for g3,d3 in T:
  for g4,d4 in e4(g3,d3,cap):
   n4+=1
   for g,d5 in extend5(g4,d3,d4,cap):
    n5+=1;k=keys(g)
    if k in seen:continue
    seen.add(k);gg=unpack(np.frombuffer(k,dtype=np.uint8).astype(int)-100)
    result=row36(gg)
    if result is None:continue
    R,A,b,U,v=result;M=np.vstack((A,U)).astype(object);bv=np.r_[b,v].astype(object);t=np.zeros(len(bv),dtype=object)
    for j,w in FARK[k.hex()]:t[j]=int(w)
    assert min(t[len(A):])>=0 and min(t@M)>=0 and t@bv<0
    cols+=len(R);minmargin=min(minmargin,-int(t@bv));used.add(k.hex())
 assert used==set(FARK) and (len(T),n4,n5,len(seen),len(used))==(262,1394,2029,205,205)
 d5,d6,d7=2253510,22783459,191804860
 assert 64*(d6-1)**5<3*d5**6<=64*d6**5 and 64*(d7-1)**6<d6**7<=64*d7**6
 print('PASS',len(T),n4,n5,len(used),'actual station columns',cols,'minimum strict margin',minmargin,'determinants',d5,d6,d7)
if __name__=='__main__':proof()
