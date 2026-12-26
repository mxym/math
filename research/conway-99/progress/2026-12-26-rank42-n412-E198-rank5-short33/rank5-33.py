import numpy as np,itertools as I
from functools import cache
from collections import Counter,defaultdict
def adj3(T):
 a,f,e=map(int,T[0]);_,b,d=map(int,T[1]);_,_,c=map(int,T[2])
 return np.array([[b*c-d*d,e*d-f*c,f*d-b*e],[e*d-f*c,a*c-e*e,e*f-a*d],[f*d-b*e,e*f-a*d,a*b-f*f]],dtype=np.int64)
def proj_mat(R):
 d=len(R)
 tv=np.array([x for x in I.product(range(-1,2),repeat=d)if x>(0,)*d],np.int64)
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
   if len(minor_rank_p(F))!=2:continue
   if any((G[i,i]*y-r[i]*r[i])%7 not in (0,1,2,4)for i in range(4)):continue
   if proj_mat(F): yield F.copy(),int(d5i)
def psd(a):
# rational-free recursive PSD test, scaling the Schur complement by positive diagonal.
 while a:
  ix=next((i for i,row in enumerate(a)if row[i]>0),None)
  if ix is None:return all(x==0 for row in a for x in row)
  v=a[ix];d=v[ix];I=[i for i in range(len(a))if i!=ix]
  a=[[d*a[i][j]-v[i]*v[j]for j in I]for i in I]
  if any(row[i]<0 for i,row in enumerate(a)):return False
 return True


from math import comb,isqrt
from collections import Counter
def divs(m):
 for k in range(1,isqrt(m)+1):
  if m%k==0:
   yield k
   if k*k!=m:yield m//k
def pmul(a,b):
 x=[0]*(len(a)+len(b)-1)
 for i,s in enumerate(a):
  for j,t in enumerate(b):x[i+j]+=s*t
 return x
def charK(h,p,c,d,t):
 a=[d,p,1];b=[t,c,h];u=[0]+pmul(a,a);v=pmul(b,b)
 for j,z in enumerate(v):u[j]-=z
 # polynomial in z obtained from y=z+49
 return [sum(u[k]*comb(k,j)*49**(k-j) for k in range(j,6))for j in range(6)]
def herm(f):
 s=[5]
 for j in range(1,9):
  if j<=5:s.append(-sum(f[i]*s[j-i]for i in range(1,j))-j*f[j])
  else:s.append(-sum(f[i]*s[j-i]for i in range(1,6)))
 return [[s[i+j]for j in range(5)]for i in range(5)]
def test5(D,ct,keep):
 N=443;ell=686;dK=D*ell
 assert dK%7**6==0
 m=dK//7**6
 for k in divs(m):
  for eps in [-1,1]:
   x=k*eps;y=(m//k)*eps
   if (x-y)%2:continue
   for h in range(-isqrt(5*N),isqrt(5*N)+1):
    if (44+h)%14!=7:continue
    p=(h*h-N)//2
    d=49*((x-y)//2-49-p)
    if 5**4*d*d>25*N**4:continue
    cm=isqrt(100*N**3//125);rem=(-1-h-p)%49
    for c in range(-cm+(rem+cm)%49,cm+1,49):
     if c%2!=p%2:continue
     t=343*(-(x+y)//2-7*h-c//7)
     if 5**5*t**2>N**5 or t%2!=d%2:continue
     f=[1,-h,p,-c,d,-t]
     assert sum(f[j]*7**(5-j)for j in range(6))==343*x
     assert sum(f[j]*(-7)**(5-j)for j in range(6))==343*y
     ct['arith']+=1
     if not psd(herm(f)):continue
     ct['real']+=1
     s=[v for v in charK(h,p,c,d,t)if v];assert s[0]==-dK
     if sum(v*w<0 for v,w in zip(s,s[1:]))!=1:continue
     ct['sig']+=1;keep.append((D,h,p,c,d,t))


def ddet(a):
 if not a:return 1
 return sum((-1)**j*int(x)*ddet([r[:j]+r[j+1:]for r in a[1:]])for j,x in enumerate(a[0]))
def snf(G):
 from math import gcd
 w=1;ds=[]
 for k in range(1,6):
  m=0
  for rows in I.combinations(range(5),k):
   for cols in I.combinations(range(5),k):m=gcd(m,ddet([[int(G[i,j])for j in cols]for i in rows]))
  assert m%w==0;ds.append(m//w);w=m
 return ds
def main():
 Dmax=3320000;T=list(prefix3(Dmax));n=0;C=defaultdict(list)
 for t,td in T:
  for g,d4 in e4(t,td,Dmax):
   n+=1
   for v,d5 in extend5(g,td,d4,Dmax):C[d5].append(v)
 count=(len(T),n,sum(map(len,C.values())),len(C),min(C),max(C))
 assert count==(599,3122,2031,32,2853760,3313380)
 for k,ell in [(1,1372),(2,1372),(3,1372),(4,686),(5,686)]:
  q=5-k;assert 49**q*(198+49*q)**k<k**k*min(C)*ell
 assert 49**4*394//686==3310979<Dmax
 tally=Counter();kept=[]
 for d in sorted(C):test5(d,tally,kept)
 assert tally=={'arith':159054,'real':9,'sig':2}
 assert set(kept)=={(3161088,-23,43,-21,0,0),(3161088,19,-41,21,0,0)}
 for D,h,p,c,d,t in kept:
  a=pmul(pmul([0,0,1],[1,2,1]),[(-21 if h==19 else 21),1])
  assert a==[-t,d,-c,p,-h,1]
 assert len(C[3161088])==7
 for G in C[3161088]:assert snf(G)==[1,1,28,84,1344]
 assert sum((686*v)%16!=0 for v in (1,1,28,84,1344))==4
 print('PASS E198 real rank five cannot fit on 33 sites:',count,dict(tally),'7 final Grams all require 4 generators mod 16 versus at most 3')
if __name__=='__main__':main()
