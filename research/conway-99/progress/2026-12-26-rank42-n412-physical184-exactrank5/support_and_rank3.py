
from fractions import Fraction as F
from math import isqrt,comb
# Necessary conditions only. Subset size n, number of required -4 modes k.
def admissible(n,k):
 L=3+F(n,9);good=[]
 for e in range(n*L//2+1):
  d=F(2*e,n);b=d.numerator//d.denominator
  mlo=(2*b+1)*2*e-n*b*(b+1)
  mhi=2*(min((2*L-7)*2*e+n*L*(7-L),(L-4)*2*e+4*L*n)//2)
  for M in range(mlo,mhi+1,2):
   # Rational lower bound to sqrt(M/n); every operation checks an inequality outward.
   ell=max(d,F(isqrt(10**6*M//n),1000));s=6*e-6*n-70*k
   z=max(3*ell*ell-7*ell-6,F(s,n-k))if ell>=3 else F(s,n-k)
   rhs=4900*k+z*z+(s-z)**2/(n-k-1)
   if 27*M-10*e+36*n>=rhs:good.append((e,M,(27*M-10*e+36*n-rhs)//306))
 return good


from math import isqrt
def cube_data(E):
 n=E+147;poss=[]
 for h in range(-isqrt(3*n),isqrt(3*n)+1):
  if (h+44)%7 or (h+44)//7%2!=1:continue
  q=(h*h-n)//2
  if 2*q!=h*h-n:continue
  for z in range(-isqrt(n**3//27),isqrt(n**3//27)+1):
   if z%7 or (1+h+q+z)%49:continue
   disc=h*h*q*q-4*q*q*q-4*h*h*h*z-27*z*z+18*h*q*z
   if disc<0:continue
   dp=(343-49*h+7*q-z)*(-343-49*h-7*q-z)
   if dp:poss.append((h,q,z,dp,disc))
 return poss

from math import isqrt
def ds(n):
 for j in range(1,isqrt(n)+1):
  if n%j==0:
   yield j
   if j*j!=n:yield n//j


import itertools as I
def ternary(D):
 S=set()
 for a in range(22,2*isqrt(D)+2,2):
  if 27*a**3>64*D:break
  if a==24:continue
  for f in range(a//2+1):
   for b in range(a,2*isqrt(D)+a+2,2):
    if b==24:continue
    u=a*b-f*f
    if 3*u*u>4*a*D:break
    for e in range(a//2+1):
     for d in range(-(u//2+e*f)//a-2,(u//2+e*f)//a+3):
      dv=a*d-f*e
      if 2*abs(dv)>u:continue
      t=D+a*d*d+b*e*e-2*f*e*d
      if t%u:continue
      c=t//u
      if c<a or c%2 or a*c-e*e<u or c==24:continue
      # G mod seven has rank two with anisotropic quotient.
      if not any(q%7 for q in (u,a*c-e*e,b*c-d*d)):continue
      if any(q%7 not in (0,1,2,4)for q in (u,a*c-e*e,b*c-d*d)):continue
      # stronger test any isotropic mod7 vector belongs to radical.
      L=[(1,x,y)for x in range(7)for y in range(7)]+[(0,1,y)for y in range(7)]+[(0,0,1)]
      def ev(v):
       i,j,k=v;return a*i*i+b*j*j+c*k*k+2*f*i*j+2*e*i*k+2*d*j*k
      rad=[(i,j,k)for i,j,k in L if not ev((i,j,k))%7]
      if len(rad)!=1:continue
      if any(ev(v)<a or ev(v)==24 for v in I.product(range(-1,2),repeat=3) if v!=(0,0,0)):continue
      S.add((a,b,c,f,e,d,rad[0]))
 return S

import numpy as np
from functools import cache
def adj(G):
 a,f,e=map(int,G[0]);_,b,d=map(int,G[1]);_,_,c=map(int,G[2]);return np.array([[b*c-d*d,e*d-f*c,f*d-b*e],[e*d-f*c,a*c-e*e,e*f-a*d],[f*d-b*e,e*f-a*d,a*b-f*f]],dtype=np.int64)
def spec3(h,q,z,D,gg):
 a,b,c,f,e,d,rad=gg;G=np.array([[a,f,e],[f,b,d],[e,d,c]],dtype=np.int64);A=adj(G)
 rad=np.array(rad,dtype=int);Id=np.eye(3,dtype=int)
 # every column B+I is a multiple mod7 of the radical.
 def columns(j):
  bound=[isqrt(331*int(G[j,j])*int(A[i,i])//D)for i in range(3)]
  C=[]
  for t in range(7):
   rr=(rad*t-Id[j])%7
   C.extend(I.product(*[range(-v+int((w+v)%7),v+1,7)for v,w in zip(bound,rr)]))
  C=np.array(C,dtype=np.int64)
  return C[np.sum((C@G)*C,axis=1)<=331*G[j,j]]
 U,V=columns(0),columns(1);GU,GV=U@G,V@G
 by={k:np.flatnonzero(GV[:,0]==k)for k in set(GV[:,0])}
 pairs1=[];pairs2=[]
 for i,target in enumerate(GU[:,1]):
  if target in by:
   ix=by[target];pairs1.extend([i]*len(ix));pairs2.extend(ix)
 if not pairs1:return []
 X=U[pairs1];Y=V[pairs2];Z2=h-X[:,0]-Y[:,1];T1=GU[pairs1][:,2]-e*Z2;T2=GV[pairs2][:,2]-d*Z2
 Z0=b*T1-f*T2;Z1=a*T2-f*T1;den=a*b-f*f
 ok=(Z0%den==0)&(Z1%den==0);X,Y,Z0,Z1,Z2=X[ok],Y[ok],Z0[ok]//den,Z1[ok]//den,Z2[ok]
 Z=np.column_stack((Z0,Z1,Z2))
 if not len(Z):return []
 # matrix B represented by usual row/column convention.
 B=np.stack((X,Y,Z),axis=2);BB=B@B
 ok=np.trace(BB,axis1=1,axis2=2)==331;B=B[ok];BB=BB[ok]
 if not len(B):return []
 det=np.sum(B[:,:,0]*np.cross(B[:,:,1],B[:,:,2]),axis=1)
 ok=(det==z)&np.all(((B+Id)@rad-rad)%7==0,axis=1)
 B=B[ok];BB=BB[ok]
 if not len(B):return []
 L=(BB-49*Id)@A;ok=np.all(L%D==0,axis=(1,2));L=L[ok]//D;B=B[ok]
 if not len(B):return []
 ok=np.all(np.diagonal(L,axis1=1,axis2=2)%2==0,axis=1);B=B[ok];L=L[ok]
 if not len(B):return []
 for x,y in zip(B,L):
  assert np.all(y==y.T) and np.all(x.T@G==G@x)
 return [(zz.tolist(),ll.tolist())for zz,ll in zip(B,L)]

import numpy as np,itertools as I

def run():
 for h in range(20,31):
  for m in range(4,42):
   b=99-h-m
   for ell in (0,1):assert m*(29*b-198*ell)**2>49*b*(99-m)*(99-b)
 for edges in I.product((0,1),repeat=3):
  x,y,z=edges;assert 36-x-y-z+sum(comb(i,2)for i in (x+y,x+z,y+z))>=35
 x=admissible(32,6);assert len(x)==102 and max(z for e,M,z in x)==5
 # Monotonicity by extending a less than full set with arbitrary vertices.
 assert not admissible(31,6)and not admissible(32,7)and not admissible(28,5)
 P=[]
 for h,q,z,DM,di in cube_data(184):
  for D in ds(abs(DM)):
   if D%14 or (DM//D)%14 or 64*D<27*22**3:continue
   P.append((h,q,z,DM,D,DM//D))
 TT={D:ternary(D)for D in sorted(set(x[4]for x in P))}
 stats=(len(P),len(TT),sum(map(len,TT.values())),sum(len(TT[x[4]])for x in P));assert stats==(96,63,2129,3028)
 V=[]
 for h,q,z,dm,D,l in P:
  for g in sorted(TT[D]):
   for B,L in spec3(h,q,z,D,g):V.append((h,q,z,dm,D,g,B,L))
 assert len(V)==4 and all(x[:5]==(19,15,-35,602112,14336)and x[5][:6]==(22,22,32,6,0,0)for x in V)
 print('PASS E184: container <=32, repeated extra <=2, rank <=5; complete ternary',stats,'4 operators all need >=38 support sites')
if __name__=='__main__':run()
