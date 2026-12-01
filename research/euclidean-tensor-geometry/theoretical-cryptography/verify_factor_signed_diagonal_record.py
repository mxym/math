
from fractions import Fraction
from itertools import combinations
from random import Random
N=1<<15;n=15;h=6758;mask=N-1
def sub(m):
 x=m
 while True:
  yield x
  if not x:return
  x=(x-1)&m
def bits(x,i):return x>>i&1
def B(g):return sum(1<<x for x in g)
def original():
 r=Random(2026113015)
 for _ in range(200000):
  T=[];S=set()
  for j in range(3):
   w=list(range(15));r.shuffle(w)
   M=[w[i:i+3] for i in range(0,15,3)]
   E={tuple(sorted(z)) for a in M for z in combinations(a,2)}
   if E&S:break
   S|=E;T.append(M)
  if len(T)==3:return T
 raise AssertionError
def a0(x):return bits(x,0)^(bits(x,1)&bits(x,12))
def active(x):return bool(a0(x)|bits(x,11))
def reflect(v,u,g,sel=None):
 a=u&-u;b=u^a
 assert b and not b&(b-1)
 w=[2*c for c in v]
 for x in sub(mask^(u|g)):
  x|=g
  if sel is not None and not sel(x):continue
  y=x|a;z=x|b;j=y|b;t=(v[x]-v[y])-(v[z]-v[j])
  w[x]-=t;w[y]+=t;w[z]+=t;w[j]-=t
 return w
def stage():
 M=original()
 v=[int(not x&h) for x in range(N)];q=0
 for j in range(13):
  H=h^(mask if j&1 else 0)
  for g in M[j%3]:
   t=B(g);u=t&H;c=t^u
   if u.bit_count()==2:v=reflect(v,u,c);q+=1
   else:
    assert u.bit_count()==1
    for a in sub(mask^t):
     x=a|c;y=x|u;v[x],v[y]=v[y],v[x]
 v=reflect(v,16|16384,32,active);q+=1
 assert q==33 and sum(x*x for x in v)==1<<(2*q+8)
 return v,q
def pair(x):
 r=bits(x,11)^(a0(x)&bits(x,14))
 f=r&bits(x,4)
 y=x^(bits(x,1)&f)^(bits(x,6)<<10)^(f<<12)
 return y,bits(x,7)^(bits(x,2)&r)
def modes(v,q):
 from math import isqrt
 H=B((3,5,7,8,9,10,13));Q=mask^H;X=list(sub(Q));Xr={x:i for i,x in enumerate(X)}
 P=sorted(sub(H))
 C=[]
 for x in X:
  a=[v[x|p] for p in P]
  t=1
  while t<len(a):
   for k in range(0,len(a),2*t):
    for j in range(k,k+t):
     u,w=a[j],a[j+t];a[j],a[j+t]=u+w,u-w
   t*=2
  C.append(a)
 masses=[sum(c[i]**2 for c in C) for i in range(128)]
 den=1<<(2*q+8+7)
 assert sum(masses)==den and min(masses)>0
 phys=0
 pairs=[]
 for j,p in enumerate(P):
  if p&128:continue
  j2=j^(1<<2)
  assert P[j2]==(p|128)
  pairs.append(masses[j]*masses[j2])
  for i,x in enumerate(X):
   y,sg=pair(x)
   phys+=2*(-1)**(sg^bits(y&p,10))*C[i][j]*C[Xr[y&Q]][j2]
 assert len(pairs)==64
 L=sorted(pairs)
 low=high=0;lim=0
 for t in L:
  th=isqrt(t)
  low+=2*th;high+=2*(th+1)
  if 20*high<=den:lim+=1
  if 20*low>den:break
 assert len(L)==64 and 20*low>den
 return (Fraction(phys,den),lim,Fraction(min(masses),den))
def eff(v):
 H=B((3,5,6,7,8,9,10,13));Z=mask^H
 X=list(sub(Z));G=list(sub(H))
 L=[[v[x|b] for b in G] for x in X]
 R=[[(-1)**bits(b,7)*v[x|b^(bits(b,6)<<10)] for b in G] for x in X]
 # XOR has higher precedence than OR.
 E=[[0]*128 for _ in X]
 for i,A in enumerate(L):
  for j in range(i+1):
   E[j][i]=E[i][j]=sum(a*b for a,b in zip(A,R[j]))
 # independent ordered-factor symmetry spot checks
 for i,j in [(5,17),(25,0),(127,99),(0,127)]:
  assert E[i][j]==sum(a*b for a,b in zip(L[i],R[j]))
 return E,X
def inertia(M,diag=0):
 K=[v[:] for v in M];m=len(K)
 for i in range(m):K[i][i]+=diag
 prev=1;neg=0
 for i in range(m):
  a=K[i][i]
  if not a:raise AssertionError(('zero leading minor',i,diag))
  neg+=(a<0)!=(prev<0)
  for j in range(i+1,m):
   x=K[j][i]
   for l in range(j,m):
    v,r=divmod(a*K[j][l]-x*K[i][l],prev)
    assert r==0
    K[l][j]=K[j][l]=v
  prev=a
 return neg

def grouped(v,q):
 H=B((3,5,7,8,9,10,13));Q=mask^H
 t0=[(t,(-1)**bits(t,7)) for t in sub(H)]
 a=0
 for x in sub(Q):
  y,s=pair(x); z=y&Q
  if x>z:continue
  c=sum(sign*v[x|t]*v[y^t] for t,sign in t0)
  a+=(-1)**s*c*(1 if x==z else 2)
 return Fraction(a,1<<(2*q+8))

def diagonal(v,q,verify_total=False):
 from heapq import heappush, heapreplace
 H=B((3,5,6,7,8,9,10,13));Q=mask^H
 j=[(u,u^(bits(u,6)<<10),(-1)**bits(u,7)) for u in sub(H)]
 heap=[];mass=trace=count=0;norm=1<<(2*q+9)
 for x in sub(Q^4096):
  y=x^4096^bits(x,1)
  r=bits(x,11)^(a0(x)&bits(x,14));f=r&bits(x,4);s=r&bits(x,2)
  for k in (0,1):
   a=(-1)**k
   z=sum(e*(v[x|u]+a*v[y|u])*(v[x|w]+a*v[y|w]) for u,w,e in j)
   factor=(-1)**(s^(k&f))
   mass+=abs(z);count+=1
   if verify_total:trace+=z*factor
   p=(abs(z),count,z*factor)
   if len(heap)<30:heappush(heap,p)
   elif p>heap[0]:heapreplace(heap,p)
 assert count==128
 drop=mass-sum(r[0] for r in heap)
 est=Fraction(sum(r[2] for r in heap),norm)
 return (len(heap),est,Fraction(drop,norm),
         Fraction(drop+heap[0][0],norm),
         Fraction(trace,norm) if verify_total else None)

def benchmark(expect):
 from statistics import median
 from time import perf_counter
 f=(lambda: grouped(*stage()),lambda:diagonal(*stage()))
 aa=[[],[]]
 for j in range(13):
  for i in range(2):
   k=(i+j)%2;t=perf_counter();r=f[k]();aa[k].append(1000*(perf_counter()-t))
   assert r==expect if k==0 else abs(r[1]-expect)<=r[2]
 print('complete exact Python medians, grouped dot / signed diagonal estimate (ms)',*(median(v) for v in aa))

if __name__=='__main__':
 import sys
 assert __debug__
 v,q=stage()
 n,est,cert,less,total=diagonal(v,q,True)
 ref=grouped(v,q);mu,omit,pmin=modes(v,q)
 assert ref==total==mu==Fraction(265563071560977371675,2361183241434822606848)
 assert n==30 and cert==Fraction(231443909214095041225,4722366482869645213696)
 assert less==Fraction(119002612719754044163,2361183241434822606848)
 assert est==Fraction(772036774657183523955,9444732965739290427392)
 assert cert<Fraction(1,20)<less and abs(est-ref)<=cert
 assert omit==5 and pmin==Fraction(36066960960257639005,9444732965739290427392)
 print('actual complete bias',ref)
 print('retained signed diagonal entries, certified bias estimate and error radius:',n,est,cert)
 print('mode pairs omittable by the pair-mass certificate:',omit)
 if '--gram' in sys.argv:
  E,X=eff(v);normal=1<<(2*q+8);I={x:i for i,x in enumerate(X)}
  c=sum((-1)**s*E[i][I[y]] for i,x in enumerate(X) for y,s in [pair(x)])
  assert Fraction(c,normal)==ref
  assert inertia(E)==63
  t=normal>>9
  m=128-inertia(E,-t)+inertia(E,t)
  assert m==75
  print('7-wire signed marginal: full rank 128, 75 abs eigenvalues above 1/512; uniform rank >=50 for .05')
 if '--benchmark' in sys.argv:benchmark(ref)
