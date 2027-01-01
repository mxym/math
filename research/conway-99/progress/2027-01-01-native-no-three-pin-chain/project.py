from fractions import Fraction as F
from math import lcm
from functools import lru_cache
from itertools import product
class Invalid(Exception):pass
def exact(a,b):
 q,r=divmod(a,b);assert not r;return q
def pivots(A):
 I=[];V=list(range(len(A)));M=[row[:]for row in A];old=1
 while M:
  a=M[0][0];x=M[0][1:];k=V.pop(0)
  if a<0 or not a and any(x):raise Invalid
  M=[row[1:]for row in M[1:]]
  if not a:continue
  I.append(k);M=[[exact(a*v-x[i]*x[j],old) for j,v in enumerate(row)]for i,row in enumerate(M)]
  old=a
 return I
def factor(A):
 I=pivots(A);n=len(I);M=[[F(A[i][j])for j in I]+[F(i==j)for j in I]for i in I]
 for i in range(n):
  p=M[i][i];assert p>0;M[i]=[u/p for u in M[i]]
  for k in range(n):
   if k!=i and (y:=M[k][i]):M[k]=[u-y*v for u,v in zip(M[k],M[i])]
 V=[row[n:]for row in M];den=lcm(*(u.denominator for row in V for u in row));Q=[[int(y*den)for y in row]for row in V]
 return I,den,Q
def calc(g,C,sg):
 n=len(g);m=n+int(not sg);u,v,w=(44,11,-2)if sg else(27,-9,1)
 H=[[u*int(i==j)+w+v*(g[i]>>j&1)for j in range(n)]for i in range(n)]
 if not sg:
  a=[189*(C>>j&1)-42 for j in range(n)];H=[r+[x]for r,x in zip(H,a)]+[a+[9702]]
 I,d,Q=factor(H)
 @lru_cache(None)
 def cov(a):
  x=[w+v*(a>>i&1)for i in range(n)]+([]if sg else[-42]);b=[x[i]for i in I]
  z=[sum(t*q for t,q in zip(b,row))for row in Q]
  if len(I)<m and any(sum(H[j][k]*t for k,t in zip(I,z))!=d*x[j] for j in set(range(m))-set(I)):return None
  return b,z
 @lru_cache(None)
 def cross(a,b):
  return sum(p*q for p,q in zip(cov(a)[0],cov(b)[1]))
 def good(S,edge):
  if any(cov(s)is None for s in S):return False
  H1=[[d*(u*(i==j)+w+v*(edge[i]>>j&1))-cross(a,b)for j,b in enumerate(S)]for i,a in enumerate(S)]
  try:pivots(H1);return True
  except Invalid:return False
 return good
