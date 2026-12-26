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
 if np.count_nonzero(ns==32)>1:return False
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
def short_screen(R):
 d=len(R);tv=unit_tv(d)
 ns=np.sum((tv@R)*tv,axis=1)
 if np.any(ns<R[0,0])or np.any(ns==24):return False
 u=tv[ns==22]
 if len(u):
  G=u@R@u.T
  if np.any((G-np.diag(np.diag(G)))**2>25):return False
 if np.count_nonzero((ns==30)|(ns==32))>1:return False
 u22=tv[ns==22];u26=tv[ns==26]
 if len(u22)and len(u26):
  a=np.abs(u22@R@u26.T)
  if np.any((a>=8)&(a<=11)):return False
 if len(u26)>1:
  a=np.abs(u26@R@u26.T);np.fill_diagonal(a,0)
  if np.any((a>=10)&(a<=13)):return False
 return True


def min5(short):
 global proj_mat
 proj_mat=short_screen if short else wide_screen
 D=2535456 if short else 1920800;n5=0;n4=0;C=Counter();L=10**20;z=unit_tv(5)
 for t,td in prefix3(D):
  for g,d4 in e4(t,td,D):
   n4+=1
   for v,qd in extend5(g,td,d4,D):
    n5+=1
    if not minor_rank_p(v):continue
    ss=z[np.sum((z@v)*z,axis=1)==22];gg=ss@v@ss.T;jj=np.abs(gg)
    if any(jj[i,k]>=8 and jj[i,j]>=8 and jj[j,k]>=8 for i,j,k in I.combinations(range(len(ss)),3)):continue
    xs=[ss[i]-(1 if gg[i,j]>0 else -1)*ss[j] for i,j in I.combinations(range(len(ss)),2)if jj[i,j]==8]
    if any(abs(int(x@v@y))not in (7,28)for x,y in I.combinations(xs,2)):continue
    L=min(L,qd);C[qd]+=1
 print('5D cap',short,n4,n5,dict(C));assert L==D and len(C)==1
 return D
for s in (False,True):
 d=min5(s);floor=26245543 if s else 18809049
 assert 64*(floor-1)**5<3*d**6<=64*floor**5
