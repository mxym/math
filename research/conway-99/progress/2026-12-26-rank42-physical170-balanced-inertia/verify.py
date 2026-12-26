
from math import isqrt
def quartet(E,signature):
 assert E==170 and signature in (1,3)
 N=196+E;P=[]
 for h in range(-isqrt(4*N),isqrt(4*N)+1):
  if (h+44)%14:continue
  p=(h*h-N)//2;cm=isqrt(N**3//4);dm=N*N//16
  for c in range(-cm,cm+1):
   if c%2 or c%7 or (1+h+p+c)%49:continue
   for t in range(-dm//49*49,dm+1,49):
    if abs(t)*16>N*N:continue
    d=(2401+49*p+t)**2-(343*h+7*c)**2
    if d>=0:continue
    # cardinality positive of M and B-real via Cauchy/Hankel.
    A=98+p;X=2401+49*p+t;Y=49*h+c
    s=[1,2*A-h*h,A*A+2*X-49*h*h-2*h*Y,2*A*X-Y*Y-98*h*Y,d]
    H=[x for x in s if x];vs=sum(a*b<0 for a,b in zip(H,H[1:]))
    if vs!=signature:continue
    # Hermite gram of monomials 1,B,B²,B³
    S=[4,h,N,h*N-p*h+3*c];S.append(h*S[3]-p*S[2]+c*h-4*t)
    S.append(h*S[4]-p*S[3]+c*S[2]-t*h);S.append(h*S[5]-p*S[4]+c*S[3]-t*S[2])
    mat=[[S[i+j] for j in range(4)]for i in range(4)]
    if not psd(mat):continue
    for ell in range(-49,-1100,-49):
     if ell%4 not in (0,1) or d%ell:continue
     D=d//ell
     if D*968<65450827 or D%49 or D%4 not in (0,1):continue
     P.append((h,p,c,t,d,D,ell))
 return P
def psd(a):
# rational-free recursive PSD test, scaling the Schur complement by positive diagonal.
 while a:
  ix=next((i for i,row in enumerate(a)if row[i]>0),None)
  if ix is None:return all(x==0 for row in a for x in row)
  v=a[ix];d=v[ix];I=[i for i in range(len(a))if i!=ix]
  a=[[d*a[i][j]-v[i]*v[j]for j in I]for i in I]
  if any(row[i]<0 for i,row in enumerate(a)):return False
 return True

import numpy as np,itertools as I
from functools import cache
from collections import Counter,defaultdict
def adj3(T):
 a,f,e=map(int,T[0]);_,b,d=map(int,T[1]);_,_,c=map(int,T[2])
 return np.array([[b*c-d*d,e*d-f*c,f*d-b*e],[e*d-f*c,a*c-e*e,e*f-a*d],[f*d-b*e,e*f-a*d,a*b-f*f]],dtype=np.int64)
def proj_mat(R,weak=False):
 d=len(R)
 tv=np.array([x for x in I.product(range(-1,2),repeat=d)if x>(0,)*d],np.int64)
 ns=np.sum((tv@R)*tv,axis=1)
 if np.any(ns<R[0,0])or np.any(np.isin(ns,[24,30,32])):return False
 u=tv[ns==22]
 if len(u):
  G=u@R@u.T
  if np.any((G-np.diag(np.diag(G)))**2>(81 if weak else 25)):return False
 if np.count_nonzero(ns==26)>1 or (np.any(ns==26)and np.any(ns==28)):return False
 return True
def triples(DD,weak=False):
 D=max(DD)
 assert D<180000 # the complete spectral determinant lists are generated first
 for a in range(22,50,2):
  if a in [24,30,32]:continue
  if 3**6*a**4>4**6*D:break
  for f in range(a//2+1):
   for b in range(a,120,2):
    B=a*b-f*f
    if 27*B**3>64*a*a*D:break
    if b in [24,30,32]or B%7 not in (0,1,2,4):continue
    for e in range(a//2+1):
     for d in range((2*f*e-B)//(2*a)-1,(2*f*e+B)//(2*a)+2):
      v=a*d-f*e
      if 2*abs(v)>B:continue
      for c in range(a,200,2):
       Tdet=B*c-a*d*d-b*e*e+2*f*e*d
       if Tdet<=0 or 4*a*Tdet<3*B*B:continue
       if 3*Tdet*Tdet>4*B*D:break
       if c in [24,30,32] or Tdet%7:continue
       if any(t%7 not in (0,1,2,4)for t in [a*c-e*e,b*c-d*d]):continue
       T=np.array([[a,f,e],[f,b,d],[e,d,c]],np.int64)
       if proj_mat(T,weak):yield T,Tdet
def extend(T,Td,DD,weak=False):
 a,f,e=map(int,T[0]);_,b,d=map(int,T[1]);_,_,c=map(int,T[2])
 B=a*b-f*f;ad=adj3(T);Dmax=max(DD);v=a*d-f*e
 # KZ contractions on fourth column g,h,j.
 r=[]
 for g in range(a//2+1):
  for h in range((2*f*g-B)//(2*a)-1,(2*f*g+B)//(2*a)+2):
   w=a*h-f*g
   if 2*abs(w)>B:continue
   # mu34 condition: 2 |aB*j-B*eg-v*w| <= a*Td
   z=B*e*g+v*w
   for j in range((2*z-a*Td)//(2*a*B)-1,(2*z+a*Td)//(2*a*B)+2):
    if 2*abs(a*B*j-z)<=a*Td:r.append((g,h,j))
 R=np.array(r,np.int64);AR=R@ad;good=np.all(AR%7==0,axis=1)
 R=R[good];AR=AR[good];C=np.sum(AR*R,axis=1)
 for D in DD:
  if 4*B*D<3*Td*Td:continue
  y=C+D;ok=(y%(2*Td)==0)&(y>=a*Td)&(~np.isin(y,[24*Td,30*Td,32*Td]))
  for x,j in zip(R[ok],y[ok]//Td):
   V=np.empty((4,4),np.int64);V[:3,:3]=T;V[3,:3]=x;V[:3,3]=x;V[3,3]=j
   # rank2 anisotropic gram mod7: every two-site principal minor 0/QR and all three-coordinate minors vanish
   valid=True
   for i in range(3):
    if (int(T[i,i])*int(j)-int(x[i])**2)%7 not in (0,1,2,4):valid=False;break
   if not valid:continue
   for i,jj in [(0,1),(0,2),(1,2)]:
    q=int(T[i,i]);s=int(T[jj,jj]);p=int(T[i,jj]);y1=int(x[i]);y2=int(x[jj])
    if ((q*s-p*p)*int(j)-s*y1*y1-q*y2*y2+2*p*y1*y2)%7:valid=False;break
   if not valid or not proj_mat(V,weak):continue
   yield D,V

def run(s,vw=False):
 pp=quartet(170,s);D=sorted(set(x[-2]for x in pp));T=list(triples(D,vw));found=[]
 for g,td in T:
  for d,V in extend(g,td,D,vw):found.append((d,V.tolist()))
 print('all',s,vw,len(pp),len(D),len(T),len(found),sorted(set(d for d,V in found)),flush=True)
 return pp,D,T,found
a=run(1,True)
b=run(1)
c=run(3)

assert (len(a[0]),len(a[1]),len(a[2]),len(a[3]))==(52,40,92,15)
assert {d for d,V in a[3]}=={126224,127596,169344}
for D,v in a[3]:
 V=np.asarray(v)
 assert np.all(np.diag(V)==22) and any(abs(V[j,k])==8 for j in range(4)for k in range(j))
assert (len(b[0]),len(b[1]),len(b[2]),len(b[3]))==(52,40,37,0)
assert (len(c[0]),len(c[1]),len(c[2]),len(c[3]))==(127,102,0,0)
print('PASS physical E170 real frame defect has exactly 2 positive and 2 negative eigenvalues')