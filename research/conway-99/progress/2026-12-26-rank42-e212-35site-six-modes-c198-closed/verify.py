import numpy as np,itertools as I
from functools import cache
from collections import Counter,defaultdict
def adj3(T):
 a,f,e=map(int,T[0]);_,b,d=map(int,T[1]);_,_,c=map(int,T[2])
 return np.array([[b*c-d*d,e*d-f*c,f*d-b*e],[e*d-f*c,a*c-e*e,e*f-a*d],[f*d-b*e,e*f-a*d,a*b-f*f]],dtype=np.int64)
@cache
def TV(d):
 return np.array([x for x in I.product(range(-1,2),repeat=d)if x>(0,)*d],np.int64)
def proj_mat(R):
 d=len(R);tv=TV(d)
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
 # universal graph cuts on pairs of 022s. True short differences, not synthetic angles.
 i22=np.where(ns==22)[0]
 if len(i22)>1:
  su=tv[i22];gg=su@R@su.T;ag=np.abs(gg)
  if any(ag[i,k]>=8 and ag[i,j]>=8 and ag[j,k]>=8 for i,j,k in I.combinations(range(len(su)),3)):return False
  X=[su[i]-(1 if gg[i,j]>0 else -1)*su[j]for i,j in I.combinations(range(len(su)),2)if ag[i,j]==8]
  if any(abs(int(x@R@y))not in(7,28)for x,y in I.combinations(X,2)):return False
 return True
def prefix3(D):
 for a in range(22,64,2):
  if a==24:continue
  if 3**15*a**6>4**15*D:break
  for f in range(a//2+1):
   for b in range(a,100,2):
    B=a*b-f*f
    if 3**10*B**5>4**10*a**4*D:break
    if b==24 or B%7 not in (0,1,2,4):continue
    for e in range(a//2+1):
     for d in range((2*f*e-B)//(2*a)-1,(2*f*e+B)//(2*a)+2):
      v=a*d-f*e
      if 2*abs(v)>B:continue
      for c in range(a,160,2):
       td=B*c-a*d*d-b*e*e+2*f*e*d
       if td<=0 or 4*a*td<3*B*B:continue
       if 3**6*td**4>4**6*B**3*D:break
       if c==24 or td%7:continue
       if any(t%7 not in (0,1,2,4)for t in [a*c-e*e,b*c-d*d]):continue
       T=np.array([[a,f,e],[f,b,d],[e,d,c]],np.int64)
       if proj_mat(T):yield T,td
from math import isqrt
def e4(T,td,D):
 d4floor=(3*2496354**2+4*D-1)//(4*D)
 if 64*td**2*D<27*d4floor**3:return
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
 R=R[ok];AR=AR[ok];CC=np.sum(AR*R,axis=1);D4max=0
 while 27*(D4max+1)**3<=64*td**2*D:
  D4max=2*D4max+1
 h0=0;h1=D4max+1
 while h1-h0>1:
  m=(h0+h1)//2
  if 27*m**3<=64*td**2*D:h0=m
  else:h1=m
 D4max=h0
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
def extend5(G,td,d4,DG6,restrict=None):
 Dmax=isqrt(4*d4*DG6//3)
 if Dmax<2496354:return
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
  mask=(4*td*d5>=3*d4*d4)&(d5<=Dmax)&(d5>=2496354)&(d5%686==0)
  if restrict is not None:mask&=np.isin(d5,restrict)
  if not np.any(mask):continue
  F[4,4]=y
  for r,d5i in zip(R[mask],d5[mask]):
   F[4,:4]=F[:4,4]=r
   if len(minor_rank_p(F))not in (1,2):continue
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

from math import isqrt,prod,ceil
from functools import cache
from collections import Counter
import json,base64,gzip,time
T=506
def herm6(f):
 S=[6]
 for j in range(1,11):
  if j<=6:S.append(-sum(f[i]*S[j-i]for i in range(1,j))-j*f[j])
  else:S.append(-sum(f[i]*S[j-i]for i in range(1,7)))
 return [[S[i+j]for j in range(6)]for i in range(6)]
def signs6(h,p,c,d,e,t):
 f=[t,d,p,1];g=[e,c,h];a=pmul(f,f);b=[0]+pmul(g,g)
 for i,v in enumerate(b):a[i]-=v
 out=[sum(a[j]*comb(j,i)*49**(j-i)for j in range(i,7))for i in range(7)]
 s=[t for t in out if t];return sum(j*k<0 for j,k in zip(s,s[1:]))
@cache
def coeffb(k,l):
 q=6-k;s=next(s for s in range(49*q+1)if ((49*q-s)**q*(212+49*q-s)**k)<q**q*k**k*18809049*abs(l))
 # All small squares add to less than s. Maclaurin plus Cauchy bounds for every elementary symmetric sum.
 def eb(i,factor):
  # upper rational in units 1/1000 for each term
  num=0
  for a in range(k+1):
   b=i-a
   if not 0<=b<=q:continue
   num+=comb(k,a)*comb(q,b)*(isqrt(1000000*506**a*s**b//(k**a*q**b))+1)
  return num//(1000*factor)
 return [s,eb(3,7),eb(4,49),eb(5,343),eb(6,2401)]
def phen(J,ct,out):
 D=J*2401
 for k,lr in [(1,-1),(2,3),(2,4),(3,-4)]:
  q=6-k;m=J*lr;ell=lr*2401
  if 49**q*(212+49*q)**k<k**k*D*abs(ell):continue
  s,C,D4,E5,T6=coeffb(k,ell)
  for d0 in divs(abs(m)):
   for X in (d0,-d0):
    Y=m//X;w=X+Y;v=X-Y
    if w%2 or v%4:continue
    v//=2;w//=2
    for h in range(-55,56):
     if (h+44)%14:continue
     p=(h*h-506)//2
     rem=(-1-h-p)%49
     assert rem%7==0
     c7=rem//7
     if c7%2:c7+=7
     ebase=(-v-7*h-c7)%14
     assert ebase%2==0
     for tn in range(-T6,T6+1):
      dn=w-49-p-tn
      if abs(dn)>D4:continue
      for en in range(-E5+(ebase+E5)%14,E5+1,14):
       cn=-v-7*h-en
       if abs(cn)>C:continue
       c,d,e,t=7*cn,49*dn,343*en,2401*tn
       f=[1,-h,p,-c,d,-e,t];ct['arith']+=1
       # fast necessary S4 lower from positive/negative split, Cauchy on top-k beta_i². S4 >= (506-s)^2/k.
       S3=h*(506-p)+3*c;S4=h*S3-p*506+c*h-4*d
       if S4<0 or k*S4<(506-s)**2:continue
       H=herm6(f)
       if not psd(H):continue
       ct['real']+=1
       if signs6(h,p,c,d,e,t)!=k:continue
       ct['sig']+=1;out.append([D,ell,k,h,p,c,d,e,t])


P=[];sc=Counter()
for js in range(18809049//2401,53765593//2401+1):
 if 2401*js>=18809049 and js%4 in (0,3):phen(js,sc,P)
print('native E212 rank6 spectrum',dict(sc),len(P),len({r[0]for r in P}),max(r[0]for r in P),flush=True)
assert (sc['arith'],sc['real'],sc['sig'],len({r[0]for r in P}))==(2203470,2077,2077,683)
Dall=sorted({r[0]for r in P if r[0]>=25760582});assert len(Dall)==161
Dmax=max(Dall);TLOOK={d:[r[3]for r in P if r[0]==d]for d in Dall}
assert set(TLOOK[37215500])=={26} and set(TLOOK[30425472])=={-2,-30}
short_thresh=26245543
dm=np.diag_indices(6)
@cache
def lookup(d5):
 x=defaultdict(list)
 for d in Dall:x[d%(2*d5)].append(d)
 return x
def complete6(g,d4,d5,meta=False):
 # Construct exact adjugates of all prefixes for size-reduced lifts of the sixth generator.
 a=[1,int(g[0,0])];ds=[1,int(g[0,0])]
 ad=np.array([[1]],np.int64);ads=[None,ad];trans=[]
 for i in range(1,5):
  v=g[i,:i];u=ad@v;k=int(g[i,i])*ds[-1]-int(u@v)
  trans.append(u);n=i+1;AD=np.empty((n,n),np.int64);AD[:i,:i]=(k*ad+np.outer(u,u))//ds[-1]
  AD[i,i]=ds[-1];AD[i,:i]=AD[:i,i]=-u;ads.append(AD);ds.append(k);ad=AD
 assert ds[-2:]==[d4,d5]
 Ginv=ads[-1];piv=minor_rank_p(g);assert 1<=len(piv)<=2
 R0=np.array(list(I.product(range(7),repeat=len(piv))),np.int64)@g[:,piv].T%7
 z=[]
 for r0 in R0:
  W=[(i,)for i in range(int(r0[0]),int(g[0,0])//2+1,7)]
  for j in range(1,5):
   tw=trans[j-1];den=ds[j];dnum=ds[j+1];rj=int(r0[j]);L=[]
   for w in W:
    off=sum(int(tw[k])*w[k]for k in range(j));lo=-((dnum-2*off)//(2*den));hi=(dnum+2*off)//(2*den)
    L.extend(w+(o,) for o in range(lo+(rj-lo)%7,hi+1,7))
   W=L
   if not W:break
  z.extend(W)
 if not z:return
 R=np.array(z,np.int64);C=(R@Ginv);cc=np.sum(C*R,axis=1);F=np.zeros((6,6),np.int64);F[:5,:5]=g
 dmin=(3*d5*d5+4*d4-1)//(4*d4)
 candidates=lookup(d5)
 for row,her in zip(R,cc):
  for d in candidates.get((-int(her))%(2*d5),()):
   if d<dmin:continue
   yy=(int(her)+d)//d5
   if yy<g[0,0] or yy==24:continue
   if any((int(g[i,i])*yy-int(row[i])**2)%7 not in (0,1,2,4)for i in range(5)):continue
   F[5,:5]=F[:5,5]=row;F[5,5]=yy
   if len(minor_rank_p(F))!=2 or not proj_mat(F):continue
   if meta:yield F.copy(),d
   else:yield d

import argparse
parser=argparse.ArgumentParser()
parser.add_argument('--part',type=int,choices=range(4),default=None,help='split the full late-cut check into four independent parts')
parser.add_argument('--early',action='store_true',help='apply exactly the same two true-field screens already on prefixes (faster)')
args=parser.parse_args()
def forbidden(G):
 s=TV(len(G));N=np.sum((s@G)*s,axis=1)
 w=s[N==28]
 if len(w)>1 and np.any(np.abs(w@G@w.T)==14):return 1
 w=s[N==22]
 if len(w)>2 and np.any((np.abs(w@G@w.T)==8).sum(axis=1)>=2):return 2
 return 0
def Hmin(g):
 # exact adjugate from the symmetric Schur update
 ad=np.array([[1]],np.int64);det=int(g[0,0])
 for i in range(1,len(g)):
  v=g[i,:i];w=ad@v;d=int(g[i,i])*det-int(v@w);a=np.empty((i+1,i+1),np.int64);a[:i,:i]=(d*ad+np.outer(w,w))//det;a[i,i]=det;a[i,:i]=a[:i,i]=-w;ad=a;det=d
 assert np.array_equal(g@ad,det*np.eye(len(g),dtype=int));V=TV(6);return int(np.min(np.sum(V*(V@ad),1)))

def go():
 h=Counter();V=[];Vsave=[];T=list(prefix3(Dmax));print('terminal six35',len(T),len(Dall),flush=True)
 for i,(g3,d3)in enumerate(T):
  if args.part is not None and i%4!=args.part:continue
  if forbidden(g3):continue
  for g4,d4 in e4(g3,d3,Dmax):
   if 4*Dmax*d4<3*2496354**2 or forbidden(g4):continue
   h['four']+=1
   for g,d5 in extend5(g4,d3,d4,Dmax):
    if forbidden(g):continue
    h['five']+=1
    for full,det in complete6(g,d4,d5,True):
     h['six']+=1;ff=forbidden(full)
     if ff:h['shell'+str(ff)]+=1;continue
     h['real']+=1;mm=Hmin(full);h['floor'+str(mm)]+=1
     if mm<2496354:
      h['primitive_hyperplane']+=1;continue
     if min(TLOOK[det])>12:
      h['exterior_even_dimension']+=1;continue
     raise AssertionError(('unexcluded Gram',det,mm,full.tolist(),TLOOK[det]))
  if i%350==0:print('SIX35',i,dict(h),flush=True)
 print('FINSIX35',h,len(Vsave),flush=True)
 import json,base64,zlib
 print('PASS: E212 has no physical six-dimensional defect within 35 sites; partition',args.part,flush=True)
if __name__=='__main__':go()
