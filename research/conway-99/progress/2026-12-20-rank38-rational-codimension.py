"""Rank-38 local 7-adic and full rational lattice checks.
Standard library only: python3 verify.py rank38-secondary-controls.json
Fixtures store complete symmetric adjacency row bitmasks in vertex order.
"""
from itertools import combinations
from math import isqrt
import json,sys
def cols(a,p):return [[r[j] for j in p] for r in a]
def block(a,p,q):return [[a[i][j] for j in q] for i in p]
def tr(a):return list(zip(*a))
def mul(a,b):return [[sum(x*y for x,y in zip(r,c)) for c in tr(b)] for r in a]
def plusinv(a,m):
 n=len(a);t=[[v%m for v in row]+[int(i==j) for j in range(n)] for i,row in enumerate(a)]
 for k in range(n):
  it=next(i for i in range(k,n) if t[i][k]%7!=0);t[it],t[k]=t[k],t[it]
  fac=pow(t[k][k],-1,m);t[k]=[(v*fac)%m for v in t[k]]
  for i in range(n):
   if i!=k:
    fac=t[i][k];t[i]=[(x-fac*y)%m for x,y in zip(t[i],t[k])]
 return [row[n:] for row in t]
def profile7(a):
 n=len(a);t=[[x%7 for x in row] for row in a];p=[];det=1
 for j in range(n):
  h=len(p);ii=next((i for i in range(h,n) if t[i][j]),None)
  if ii is None:continue
  t[h],t[ii]=t[ii],t[h];det=det*(-1 if h!=ii else 1)*t[h][j]%7
  div=pow(t[h][j],-1,7);t[h]=[u*div%7 for u in t[h]]
  for i in range(h+1,n):
   coef=t[i][j];t[i]=[(x-coef*y)%7 for x,y in zip(t[i],t[h])]
  p.append(j)
 return p,det
def profile(a):
 p=profile7(a)[0]
 return p,profile7(block(a,p,p))[1]
def psddet(a):
 # On a PSD Gram, nonzero pivots in natural order give a principal basis;
 # the last Bareiss divisor is the determinant of that basis, not just its sign.
 n=len(a);t=[r[:] for r in a];p=[];prev=1
 for i in range(n):
  k=t[i][i]
  if k<0 or (not k and any(t[i][i+1:])):raise AssertionError('not PSD')
  if not k:continue
  for j in range(i+1,n):
   for l in range(j,n):
    num=k*t[j][l]-t[i][j]*t[i][l];assert num%prev==0;t[j][l]=t[l][j]=num//prev
  prev=k;p.append(i)
 return p,prev

from fractions import Fraction
def diag(A):
 n=len(A);t=[r[:] for r in A];p=[];ds=[1];prev=1
 for i in range(n):
  k=t[i][i]
  if k<0 or (not k and any(t[i][i+1:])):raise AssertionError('not PSD')
  if not k:continue
  for j in range(i+1,n):
   for l in range(j,n):
    num=k*t[j][l]-t[i][j]*t[i][l];assert num%prev==0;t[j][l]=t[l][j]=num//prev
  prev=k;p.append(i);ds.append(k)
 return p,ds
def local(x,p):
 a,b=x.numerator,x.denominator; e=0
 while a%p==0:a//=p;e+=1
 while b%p==0:b//=p;e-=1
 return e, a*pow(b,-1,p)%p
def two(x):
 a,b=x.numerator,x.denominator;e=0
 while a%2==0:a//=2;e+=1
 while b%2==0:b//=2;e-=1
 return e,(a*pow(b,-1,8))%8
def hs(a,b,p):
 if p==2:
  e,u=two(a);f,v=two(b);return (-1 if (((u-1)//2)*((v-1)//2)+e*((v*v-1)//8)+f*((u*u-1)//8))%2 else 1)
 e,u=local(a,p);f,v=local(b,p);w=(-1 if e*f%2 else 1)*(u if f%2 else 1)*(v if e%2 else 1)%p
 return 1 if pow(w,(p-1)//2,p)==1 else -1

def fp(a,p):
 n=len(a);t=[[x%p for x in r] for r in a];sel=[];det=1
 for j in range(n):
  k=len(sel);ii=next((i for i in range(k,n) if t[i][j]),None)
  if ii is None:continue
  t[k],t[ii]=t[ii],t[k];det=det*(-1 if ii!=k else 1)*t[k][j]%p
  inv=pow(t[k][j],-1,p);t[k]=[v*inv%p for v in t[k]]
  for i in range(k+1,n):
   f=t[i][j];t[i]=[(x-y*f)%p for x,y in zip(t[i],t[k])]
  sel.append(j)
 return sel,det
def control(a,dropped,prime):
 n=len(a)-1;labels=[i for i in range(n+1) if i!=dropped];A=[[(a[i]>>j)&1 for j in labels] for i in labels]
 assert all(A[i][i]==0 and sum(A[i])<=14 for i in range(n))
 assert all(A[i][j]==A[j][i] and sum(x*y for x,y in zip(A[i],A[j]))+A[i][j]<=2 for i,j in combinations(range(n),2))
 def G(d,e,c):return [[d*(i==j)+e*A[i][j]+c for j in range(n)] for i in range(n)]
 U,d1=profile(G(3,-1,4));assert len(U)==38 and d1 in (1,2,4)
 T=G(3,-1,11);R=[i for i in range(n) if i not in U];inv=plusinv(block(T,U,U),49)
 q=mul(mul(block(T,R,U),inv),block(T,U,R));z=[[(T[i][j]-q[k][l])%49 for l,j in enumerate(R)] for k,i in enumerate(R)]
 assert all(x%7==0 for row in z for x in row);I2,d2=profile([[v//7 for v in r] for r in z]);assert len(I2)==5
 Q=G(27,-9,1);Qplus=G(44,11,-2);qp,_=diag(Qplus);P,S=diag(Q);assert len(P)==43 and len(qp)<=54
 basis=[labels[i] for i in P];d=S[-1];neg=[]
 for k,(c,e) in enumerate(zip(S,S[1:])):
  if hs(Fraction(c),Fraction(e,c),prime)<0:neg.append(k+1)
 sign=(-1 if len(neg)%2 else 1);cross=hs(Fraction(d),Fraction(d),prime);ambient=(-1 if prime in (2,7) else 1)
 assert sign*cross!=ambient
 # independent principal flag: reverse the order (including redundant sites).
 _,rev=diag(block(Q,list(reversed(range(n))),list(reversed(range(n)))))
 assert len(rev)==44
 alt=1
 for c,e in zip(rev,rev[1:]):alt*=hs(Fraction(c),Fraction(e,c),prime)
 assert alt==sign and hs(Fraction(rev[-1]),Fraction(rev[-1]),prime)==cross
 val,unit=two(Fraction(d)) if prime==2 else local(Fraction(d),prime)
 print('deleted',dropped,'physical-real',len(P),len(qp),'finite',len(U),d1,'secondary',len(I2),d2,'basis',basis)
 print('prime',prime,'det',d,'valuation',val,'unit',unit,'negative Hilbert factors at basis positions',neg,'epsilon,cross,required',sign,cross,ambient)
 if prime==41:
  t=block(Q,P,P);sl,_=fp(t,41);det42=fp(block(t,sl,sl),41)[1]
  assert val==1 and len(sl)==42 and det42==38 and pow(-det42,20,41)==40
  print('43-mark reduction: rank',len(sl),'discriminant',det42,'Euler(-disc)',pow(-det42,20,41))
 if prime==2:assert (val,unit)==(3,1) and (sign,cross,ambient)==(1,1,-1)
for name in sys.argv[1:]:
 group=json.load(open(name));old=next(c for c in group if c['name']=='secondary-square-but-rational-nonsquare')
 control(old['adjacency'],39,41);control(old['adjacency'],49,2)
