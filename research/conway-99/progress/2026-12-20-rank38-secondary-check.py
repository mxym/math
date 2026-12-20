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
def check(c):
 a=c['adjacency'];n=len(a);assert n==52 and all(0<=w<1<<n for w in a)
 A=[[(a[i]>>j)&1 for j in range(n)] for i in range(n)]
 assert all(not A[i][i] and a[i].bit_count()<=14 for i in range(n))
 assert all(A[i][j]==A[j][i] and (a[i]&a[j]).bit_count()<=2-A[i][j] for i,j in combinations(range(n),2))
 # labelled closed triangle + six physical prism components
 h=[set() for _ in range(39)]
 def edge(x,y):h[x].add(y);h[y].add(x)
 for i,j in combinations(range(3),2):edge(i,j)
 for col in range(3):
  for v in range(12):
   z=3+12*col+v;edge(col,z);edge(z,3+12*((col+1)%3)+v)
   if not v%2:edge(z,z+1)
 for i in range(39):assert h[i]=={j for j in range(39) if A[i][j]}
 for i in range(39,n):
  z=[j-3 for j in range(3,39) if A[i][j]];assert len(z)==6 and not any(A[i][:3])
  assert sorted((j%12)//2 for j in z)==list(range(6)) and all(sum(j//12==k for j in z)==2 for k in range(3))
 def G(d,e,c):return [[d*(i==j)+e*A[i][j]+c for j in range(n)] for i in range(n)]
 P,det1=profile(G(3,-1,4));assert len(P)==38 and det1 in (1,2,4)
 R=[i for i in range(n) if i not in P];T=G(3,-1,11)
 inv=plusinv(block(T,P,P),49);PP=mul(inv,block(T,P,P));assert all(x%49==int(i==j) for i,row in enumerate(PP) for j,x in enumerate(row))
 sub=mul(mul(block(T,R,P),inv),block(T,P,R));delta=[[(T[i][j]-sub[ii][jj])%49 for jj,j in enumerate(R)] for ii,i in enumerate(R)]
 assert not any(x%7 for row in delta for x in row);p2,d2=profile([[x//7 for x in row] for row in delta])
 z,det=psddet(G(27,-9,1));zz,_=psddet(G(44,11,-2));assert [len(z),len(zz)]==c['real_ranks'] and z==c['real_negative_pivots']
 assert det==psddet(block(G(27,-9,1),z,z))[1]
 assert len(z)==44 and len(p2)==6 and (d2 in(1,2,4))==c['secondary_square']
 div=9**43*7**6; q,rem=divmod(det,div);assert rem==0 and q==c['index_squared']
 print(c['name'],'physical','real',len(z),len(zz),'F7',len(P),det1,'second',len(p2),d2,'index^2',q,'integer-square',isqrt(q)**2==q)
for f in sys.argv[1:]:
 for c in json.load(open(f)):check(c)
