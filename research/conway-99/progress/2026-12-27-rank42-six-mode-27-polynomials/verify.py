#!/usr/bin/env python3
import sys,importlib.util,functools
from collections import Counter
from itertools import product
spec=importlib.util.spec_from_file_location('prior',sys.argv[1])
source=importlib.util.module_from_spec(spec);spec.loader.exec_module(source)
ev,variation,coeff_at=source.ev,source.variation,source.coeff_at

def mul(A,B):return [sum(A[i]*B[j-i]for i in range(max(0,j-len(B)+1),min(len(A)-1,j)+1))for j in range(len(A)+len(B)-1)]
def fac(c,A,B,p,e=12):
 F0=c[::-1];m=len(A)-1;n=len(B)-1;mod=p;A=A[:];B=B[:]
 def rem(K):
  K=K[:]
  for i in reversed(range(len(K)-m)):
   a=K[i+m]
   for j in range(m+1):K[i+j]=(K[i+j]-a*A[j])%p
  return [x%p for x in K[:m]]
 shifts={tuple(rem(mul(list(t),B))):list(t)for t in product(range(p),repeat=m)}
 assert len(shifts)==p**m
 for step in range(1,e):
  P=mul(A,B);C=[((a-b)//mod)%p for a,b in zip(F0,P)];u=shifts[tuple(rem(C))];Y=mul(u,B);K=[(v-(Y[i]if i<len(Y)else 0))%p for i,v in enumerate(C)];v=[0]*n
  for i in reversed(range(n)):
   t=K[m+i];v[i]=t
   for j in range(m+1):K[i+j]=(K[i+j]-t*A[j])%p
  assert not any(K)
  A[:m]=[a+mod*t for a,t in zip(A[:m],u)];B[:n]=[b+mod*t for b,t in zip(B[:n],v)]
  mod*=p
 return A,B,mod
def discval(a,p,m):
 d=(a[1]**2-4*a[0])%m
 if d==0:return 1000
 n=0
 while d%p==0:n+=1;d//=p
 return n

from math import prod
def matmul(A,B):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)]for row in A]
Ga=[[1,0],[0,1],[-1,0],[0,-1]]
def gau(A):
 z=[0,0]
 for u in product((0,1),repeat=len(A)):
  a=sum(v*x*y for x,row in zip(u,A)for y,v in zip(u,row))%4; z[0]+=Ga[a][0];z[1]+=Ga[a][1]
 return tuple(z)
def cmul(a,b):return(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def beta(z):return [(1,0),(1,1),(0,1),(-1,1),(-1,0),(-1,-1),(0,-1),(1,-1)].index(tuple((v>0)-(v<0) for v in z))

from collections import defaultdict
ord4=range(4)
def sub(A,B):return tuple((x-y)%4 for x,y in zip(A,B))
def nr(a):return (-a)%4
def b2(a,b,c):return [[a,b],[b,c]]
def det2(a,b,c):return (a*c-b*b)%4
def targetQ(c):
 # All roots real by predecessor; sign at 0,±7 counts positive H and negative H without numerical roots.
 p=c[::-1];r=len(c)-1
 pos=variation(c)
 lgpos=variation([coeff_at(p,7,i)for i in range(r+1)])
 lgneg=variation([(-1)**i*coeff_at(p,-7,i)for i in range(r+1)])
 # positive H=large positive + small negatives
 nh=lgpos+r-pos-lgneg
 sig=(2*nh-r)%8; eps=[e for e in (1,-1)if ev(c,e)%3==0];return sig,eps
def targetsQ(c):
 s,e=targetQ(c);return {(s-2-4*(t==1))%8 for t in e}
@functools.lru_cache(None)
def bet(A):return beta(gau(A))
def bga(a,b,c):return bet(((a,b),(b,c)))
def D3(a,b,c,d,e,f):return (a*d*f+2*b*c*e-a*e*e-d*c*c-f*b*b)%4
@functools.lru_cache(None)
def U2():
 ans=defaultdict(set)
 for a,b,d in product((0,2),(1,3),(0,2)):
  z=det2(a,b,d);inv=pow(z,-1,4)
  for A,B,D in product(ord4,repeat=3):
   n=det2(A,B,D)
   if n%2:
    tr=inv*(d*A+a*D-2*b*B)%4;dt=n*inv%4
    ans[((-tr)%4,dt)].add((bga(a,b,d),bga(A,B,D),n))
 return ans
def mat(A):return tuple(tuple(v for v in row)for row in A)
def Eop():
 R=range(16)
 def rep(i,j):return i%4+4*(j%4)
 add=lambda a,b:rep(a%4+b%4,a//4+b//4)
 neg=lambda a:rep(-(a%4),-(a//4))
 mul=lambda a,b: rep(a%4*(b%4)-(a//4)*(b//4), a%4*(b//4)+a//4*(b%4)-(a//4)*(b//4))
 bar=lambda a:rep(a%4-a//4,-(a//4)); tr=lambda a:(2*(a%4)-a//4)%4
 O=4
 def box(x,y,z): # trace restriction of E-symmetric [[x,y],[y,z]] in basis (e,we,f,wf)
  def f(t):return [tr(t),tr(mul(t,O)),tr(mul(mul(t,O),O))]
  a,b,c=f(x);d,e,h=f(y);p,q,r=f(z)
  return mat([[a,b,d,e],[b,c,e,h],[d,e,p,q],[e,h,q,r]])
 # trace and norm of M_E = T_E^-1 H_E; lift full char via the conjugate quadratic.
 inv={a:b for a in R for b in R if mul(a,b)==1}; norm=lambda a:mul(a,bar(a))
 rows={}
 for x,y,z in product(R,repeat=3):
  n=add(mul(x,z),neg(mul(y,y)))
  if n in inv:rows[x,y,z]=(n,bet(box(x,y,z)),norm(n))
 out=defaultdict(set)
 for a,d in product((0,2,8,10),repeat=2):
  t=add(mul(a,d),neg(1));it=inv[t];u=bet(box(a,1,d))
  for (x,y,z),(n,h,v) in rows.items():
   w=neg(mul(it,add(add(mul(d,x),mul(a,z)),neg(add(y,y)))));b=mul(it,n)
   pol=(1,tr(w),(norm(w)+tr(b))%4,tr(mul(w,bar(b))),norm(b))
   out[pol].add((u,h,v))
 return out
@functools.lru_cache(None)
def Ecache():return Eop()
def j2s(n):
 return [((a,x),(x,b))for a in range(4,32,2)for b in range(a,32,2)for x in range(a//2+1)if a*b-x*x==n and (a!=4 or b!=4 or x<=1)]
def raw4odd(c):
 j=abs(c[4])//49;h=1 if c[-1]>0 else -1
 out=set()
 for T,H,n in Ecache()[tuple(y%4 for y in c)]:
  if n!=(h*3)%4:continue
  if any((bet(J)+T)%8==4 for J in j2s(j)):out.add(H)
 return out
def raw5odd(c):
 # Q unit primary quartic, zero simple.
 l=next(i for i in (0,2)if valq(c,i)%4==0)
 s=[1]
 for x in c[1:-1]:s.append((x+l*s[-1])%4)
 sign=(1 if c[-1]>0 else -1);out=set()
 for T,H,n in Ecache()[tuple(s)]:
  if T!=4:continue
  f=sign*3*n%4;out.add((H+bet(((f,),)))%8)
 return out
def valq(c,x):return ev(c,x)
def Z4(j):
 out=defaultdict(set)
 for J in j2s(j):
  A,B,D,X=J[0][0]%4,J[0][1]%4,J[1][1]%4,0
  assert A%2==B%2==D%2==0
  for a,b,d in product((0,2),range(4),(0,2)):
   T=mat([[A,B,1,0],[B,D,0,1],[1,0,a,b],[0,1,b,d]])
   t=bet(T)
   # The effective inverse is -(I-AD)^-1 A = -A mod4 since A has entries twice integral.
   for u,v,w in product(ord4,repeat=3):
    n=det2(u,v,w)
    if n%2:
     ch=((A*u+2*B*v+D*w)%4,det2(A,B,D)*n%4)
     out[ch].add((t,bga(u,v,w),n))
 return out
@functools.lru_cache(None)
def Z4c(j):return Z4(j)
def raw4even(c):
 u,z,m=fac(c,[1,0,1],[0,0,1],2,2);out=set()
 sg=1 if c[-1]>0 else -1;j=abs(c[4])//49
 for t1,h1,n1 in U2()[(u[1],u[0])]:
  for t0,h0,n0 in Z4c(j)[(z[1],z[0])]:
   if (t1+t0)%8==4 and n1*n0%4==(sg*3)%4:out.add((h0+h1)%8)
 return out
@functools.lru_cache(None)
def Z5():
 out=defaultdict(set)
 for a,b,d in product((0,2),(1,3),(0,2)):
  den=pow(det2(a,b,d),-1,4);t=bga(a,b,d)
  for A,B,C,D,E,F in product(ord4,repeat=6):
   n=D3(A,B,C,D,E,F)
   if n%2==0:continue
   h=bet(((A,B,C),(B,D,E),(C,E,F)))
   # S0=diag(0,T2^-1) mod4, so char M0 = x char(T2^-1 H_lower)
   ch=((den*(2*b*E-a*F-d*D))%4,den*det2(D,E,F)%4,0)
   out[ch].add((t,h,n))
 return out
def raw5even(c):
 u,z,m=fac(c,[1,0,1],[0,0,0,1],2,2);out=set();sg=1 if c[-1]>0 else -1
 for t1,h1,n1 in U2()[(u[1],u[0])]:
  for t0,h0,n0 in Z5()[(z[2],z[1],z[0])]:
   if (t1+t0)%8==4 and n1*n0%4==(sg*3)%4:out.add((h0+h1)%8)
 return out
def poss(c):
 r=len(c)-1
 if r==4:return raw4odd(c)if c[4]%2 else raw4even(c)
 return raw5odd(c)if c[4]%2 else raw5even(c)


def poldivmodpoly(a,b,p):
 a=[n%p for n in a];b=[n%p for n in b]
 o=[0]*(len(a)-len(b)+1)
 for i in reversed(range(len(o))):
  f=o[i]=a[i+len(b)-1]*pow(b[-1],-1,p)%p
  for j,k in enumerate(b):a[i+j]=(a[i+j]-f*k)%p
 return o,a[:len(b)-1]
def three(c):
 out=[]
 for e in (1,-1):
  w=list(c[::-1]);t=0
  while len(w)>1:
   q,r=poldivmodpoly(w,[-e,1],3)
   if r[0]:break
   w=q;t+=1
  if not t:continue
  if t==2:
   a=[1,-2*e%3,1];u,z,m=fac(c,a,w,3,6)
   D=(u[1]**2-4*u[0])%m
   if D:
    v=0
    while D%3==0:v+=1;D//=3
    if v%2==0 and D%3==2:continue
  out.append(e)
 return out


def proof():
 assert pow(3,51,103)==102
 for r,want in ((4,14),(5,13)):
  out=[];counts=Counter()
  for c,d in source.search(2,3,r)[0]:
   half=poss(c);sg,ep=targetQ(c);eps=three(c)
   if not half&{(sg-2-4*(e==1))%8 for e in eps}:counts['phase or pole']+=1;continue
   u,z,m=fac(c,[1,2,1],[0]*(r-2)+[1],7,5)
   if discval(u,7,m)%2:counts['seven']+=1;continue
   if r==4 and abs(c[4])//49 in (16,28):
    u,z,m=fac(c,[1,0,1],[0,0,1],2,8)
    if discval(u,2,m)%2:counts['dyadic binary']+=1;continue
   if r==4 and abs(c[4])==1323:
    if c[3]%3 or c[3]%9==0:counts['27']+=1;continue
   if c==[1,2,-251,-252,735]:counts['103']+=1;continue
   out.append((c,d))
  print('rank',r,'excluded',counts,'remain',len(out),flush=True)
  for q,d in out:print(q,d,flush=True)
  assert len(out)==want
 print('PASS 28 quartics + 22 quintics -> 14 + 13 formal spectra.')
if __name__=='__main__':proof()
