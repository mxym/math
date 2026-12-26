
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
  bound=[isqrt(345*int(G[j,j])*int(A[i,i])//D)for i in range(3)]
  C=[]
  for t in range(7):
   rr=(rad*t-Id[j])%7
   C.extend(I.product(*[range(-v+int((w+v)%7),v+1,7)for v,w in zip(bound,rr)]))
  C=np.array(C,dtype=np.int64)
  return C[np.sum((C@G)*C,axis=1)<=345*G[j,j]]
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
 ok=np.trace(BB,axis1=1,axis2=2)==345;B=B[ok];BB=BB[ok]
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
def ternrow(rec):
 h,q,z,dm,D,g,bc,L=rec
 a,b,c,f,e,d,R=g;G=np.array([[a,f,e],[f,b,d],[e,d,c]],int);L=np.array(L,int);U=adj(G)
 X=np.array([x for x in I.product(*[range(-isqrt(4*v//9),isqrt(4*v//9)+1)for v in (a,b,c)])if x>(0,0,0)])
 xx=np.sum((X@U)*X,axis=1);X=X[9*xx<=4*D]
 r=np.sum((X@L)*X,axis=1);cc=np.array([0,8,16,10,18,12,6]);X=X[(r>=cc[r%7])&(r<=cc[r%7]+28)&((r-cc[r%7])%14==0)]
 for t in I.product(range(-2,3),repeat=3):
  norm=int(np.array(t)@G@t)
  if t==(0,0,0):continue
  vv=np.abs(X@np.array(t));other=norm+23-14*vv
  ok=(other>=23)&~np.isin(other,[25,27])
  if norm in (22,26,30,32):ok&=vv<=1
  X=X[ok]
 e1,e2,e3=X.T
 E=np.array([e1**2,e2**2,e3**2,e1*e2,e1*e3,e2*e3]);r=np.array([a,b,c,f,e,d])
 return E,r,X



P=[]
for h,q,z,DM,di in cube_data(198):
 for D in ds(abs(DM)):
  if D%14 or (DM//D)%14 or 64*D<27*22**3:continue
  P.append((h,q,z,DM,D,DM//D))
TT={D:ternary(D)for D in sorted(set(x[4]for x in P))}
stats=(len(P),len(TT),sum(map(len,TT.values())),sum(len(TT[x[4]])for x in P));assert stats==(131,101,3057,3207)
R=[]
for h,q,z,dm,D,l in P:
 for g in sorted(TT[D]):
  for B,L in spec3(h,q,z,D,g):R.append((h,q,z,dm,D,g,B,L))
assert len(R)==3 and all(v[5][:2]==(22,26) and v[5][3] in (8,9)for v in R[1:])
assert R[0][5][:6]==(22,34,34,10,9,-7)
print('physical E198 ordinal rank3 mother',stats,'three final integral operators',flush=True)
from collections import defaultdict,Counter
E,rv,X=ternrow(R[0]);G=np.array([[22,10,9],[10,34,-7],[9,-7,34]])
L=np.array(R[0][-1]);ee=((X@L)*X).sum(1);cc=np.array([0,8,16,10,18,12,6])[ee%7];ex=((ee-cc)//14).tolist();X=X.tolist()
tabs=defaultdict(list)
def tail(i,rest,y,z,yz,extra,ns):
 if i==7:
  tabs[y,z,yz].append((ns,extra,11-rest));return
 x,a,b=X[i]
 for n in range(min(rest,(34-y)//(a*a) if a else 99,(34-z)//(b*b)if b else 99, (2-extra)//ex[i]if ex[i]else 99)+1):
  tail(i+1,rest-n,y+n*a*a,z+n*b*b,yz+n*a*b,extra+n*ex[i],ns+(n,))
tail(0,11,0,0,0,0,())
PS=Counter();QS=Counter();WIN=[];fail=Counter()
def check(ns):

 na=[(p,n)for p,n in zip(X,ns)if n]
 # primitive modulo 2: every nonzero scalar direction is a nonempty A-even support; its weight is norm mod4
 for t in I.product([0,1],repeat=3):
  if not any(t):continue
  w=sum(n for p,n in na if sum(i*j for i,j in zip(p,t))%2)
  if w<8:fail["binary"]+=1;return False
  assert w%4==np.array(t)@G@np.array(t)%4
 # Need verify only native plane scalar projections (R=column span H in F7 may produce non-liftable extra).
 # K=HLH^T => native plane = H im L mod7. H injective so actual native coordinates = im L in F7^3.
 for t in TT:
  n=[0]*4
  for p,m in na:
   v=sum(i*j for i,j in zip(t,p))%7;n[min(v,-v%7)]+=m
  w=sum(n[1:])
  if w<16 or (w in pat and tuple(n[1:])not in pat[w]):fail["scalar"]+=1;return False
 return True
TT=set()
for t in I.product(range(7),repeat=3):
 v=tuple(int(x)for x in L@np.array(t)%7)
 if any(v):
  a=next(x for x in v if x);TT.add(tuple(z*pow(a,-1,7)%7 for z in v))
assert len(TT)==8
n16=[(1,4,3,3,4,1),(2,3,3,3,3,2)]
n17=[[0,2,3,5,5,2],[0,2,4,4,4,3],[0,3,4,2,4,4],[0,4,4,4,3,2],[1,1,3,5,4,3],[1,2,3,3,4,4],[1,3,3,4,5,1],[1,3,4,3,4,2],[1,5,5,2,2,2],[2,2,3,5,2,3],[2,2,4,3,3,3]]
pat={w:{tuple(n[j*k%7-1]+n[(-j*k)%7-1] for j in range(1,4))for k in range(1,7) for n in hh}for w,hh in [(16,n16),(17,n17)]}

def lead(i,r,y,z,a,b,d,extra,ns):
 if i==16:
  if r or y!=10 or z!=9:return
  for h,xc,k in tabs.get((34-a,34-b,-7-d),[]):
   if xc+extra>2:continue
   u=22+k;exx=extra+xc
   if (exx==1 and u>30)or(exx==2 and not 21<=u<=27):continue
   PS[u,exx]+=1
   num=h+ns
   if check(num):QS[u,exx]+=1;WIN.append(num)
  return
 x,v,w=X[i]
 av=[p[1]for p in X[i:]];aw=[p[2]for p in X[i:]]
 if not y+r*min(av)<=10<=y+r*max(av)or not z+r*min(aw)<=9<=z+r*max(aw):return
 for n in range(min(r,(34-a)//(v*v)if v else 99,(34-b)//(w*w)if w else 99,(2-extra)//ex[i]if ex[i]else 99)+1):
  lead(i+1,r-n,y+n*v,z+n*w,a+n*v*v,b+n*w*w,d+n*v*w,extra+n*ex[i],ns+(n,))
lead(7,22,0,0,0,0,0,0,())

assert sum(PS.values())==6 and not WIN and fail=={'binary':3,'scalar':3}
print('PASS physical E198 rank3 excluded: two short overlaps, 16 unsigned station rows, 6 complete joint populations, three binary / three native scalar rejections')
