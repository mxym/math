from fractions import Fraction as F
from itertools import combinations,product
from math import lcm
def inverse(M):
 n=len(M);a=[[F(t) for t in row]+[F(i==j)for j in range(n)]for i,row in enumerate(M)]
 for j in range(n):
  i=next(i for i in range(j,n)if a[i][j]);a[i],a[j]=a[j],a[i];c=a[j][j];a[j]=[v/c for v in a[j]]
  for k in range(n):
   if k!=j and (c:=a[k][j]):a[k]=[u-c*v for u,v in zip(a[k],a[j])]
 return [v[n:]for v in a]
def pivs(M):
 a=[[F(z)for z in row]for row in M];r=0;idx=[]
 for j in range(len(M)):
  i=next((i for i in range(r,len(a))if a[i][j]),None)
  if i is None:continue
  idx.append(j);a[r],a[i]=a[i],a[r];c=a[r][j];a[r]=[v/c for v in a[r]]
  for i in range(r+1,len(a)):
   if (c:=a[i][j]):a[i]=[u-c*v for u,v in zip(a[i],a[r])]
  r+=1
 return idx
def geninv(M):
 i=pivs(M);g=inverse([[M[j][l]for l in i]for j in i]);s=[[F(0)]*len(M)for _ in M]
 for j,u in enumerate(i):
  for l,v in enumerate(i):s[u][v]=g[j][l]
 return i,s
def scaled(values):
 den=lcm(*(F(v).denominator for v in values))
 return [int(v*den) for v in values]
from random import Random
def det(X):
 A=[[F(c) for c in row]for row in X];n=len(A);a=1
 for i in range(n):
  j=next((j for j in range(i,n)if A[j][i]),None)
  if j is None:return 0
  if j!=i:A[i],A[j]=A[j],A[i];a=-a
  h=A[i][i];a*=h
  for j in range(i+1,n):
   c=A[j][i]/h
   if c:
    for u in range(i+1,n):A[j][u]-=c*A[i][u]
 return a
def mm(A,B):return [[sum(v*w for v,w in zip(a,b))for b in zip(*B)]for a in A]
def eye(n):return [[int(i==j) for j in range(n)]for i in range(n)]
def run(B,C,p,t):
 G=[[0]*39 for _ in range(39)]
 def e(i,j):G[i][j]=G[j][i]=1
 e(0,1);e(0,2);e(1,2)
 for i in range(12):
  for o,v in enumerate(([j^1 for j in range(12)], B,C)):
   a=3+o*12;e(o,a+i);e(a+i,a+v[i])
  e(3+i,15+i);e(3+i,27+i);e(15+i,27+p[i])
 N=[r[3:]for r in G[3:]];I=eye(36);J=[[27*(i==j)+1-9*G[i][j]for j in range(39)]for i in range(39)]
 L=[[3*I[i][j]-N[i][j]for j in range(36)]for i in range(36)];_,li=geninv(L);_,ki=geninv(J)
 # Columns of L(e_i-e_base) span the transmitted contrasts. Represent -I-Gamma on a literal coordinate basis of this image.
 U0=[[l[j]-l[12*(j//12)]for j in range(36)]for l in L];basis=pivs(U0);U=[[row[j]for j in basis]for row in U0]
 n=len(basis);assert n==34-t
 # pick enough independent rows by padding a rectangular matrix with zeros for pivs
 uu=[list(col) for col in zip(*U)]+[[0]*36 for _ in range(36-n)]
 piv=pivs(uu);assert len(piv)==n
 T=mm(inverse([U[i]for i in piv]),mm([[-(I[i][j]+N[i][j])for j in range(36)]for i in piv],U))
 lifted=mm(U,T);assert lifted==mm([[-(x+y)for x,y in zip(a,b)]for a,b in zip(I,N)],U)
 # Two characteristic polynomials of degree 36 are identical if they agree at 37 arguments. Compute via exact integral traces (Newton) instead.
 def char(A):
  n=len(A);co=[1];M=eye(n);tr=[]
  for k in range(1,n+1):
   M=mm(M,A);tr.append(sum(M[i][i]for i in range(n)));v=-sum(x*y for x,y in zip(co,reversed(tr)));assert v%k==0;co.append(v//k)
  return co
 def mul(a,b):
  z=[0]*(len(a)+len(b)-1)
  for i,x in enumerate(a):
   for j,y in enumerate(b):z[i+j]+=x*y
  return z
 # turn the transmission into a zero-free integer matrix if integral, else keep exact rationals.
 T=[[int(v) if v.denominator==1 else v for v in row]for row in T];cc=char(T)
 rhs=char([[-(x+y)for x,y in zip(a,b)]for a,b in zip(I,N)])
 lhs=mul(cc,[1,2,1])
 for _ in range(t):lhs=mul(lhs,[1,4])
 assert lhs==rhs
 hh=mul(cc,[1,-8])
 for _ in range(18):hh=mul(hh,[1,-3])
 for _ in range(7+t):hh=mul(hh,[1,4])
 assert len(hh)==61 and hh[1]==0 and hh[2]==-240 and -hh[3]==2*(32-sum(p[i]==i for i in range(12)))
 # Independently compare complete cross-pair Schur entries on mixed pairs of geometrically allowed profiles.
 rng=Random(1187);A2=mm(G,G);ys=[]
 while len(ys)<48:
  s=sorted(u for k in range(3)for u in rng.sample(range(12*k,12*k+12),2))
  if any(N[a][b]and a//12==b//12 or 2-N[a][b]-A2[a+3][b+3]<=0 for a,b in combinations(s,2)):continue
  if any(sum(N[a][b]for b in s)>1 for a in s):continue
  y=[int(v in s)for v in range(36)]
  c=[6*v-1 for v in y];u=[1]*3+[1-9*v for v in y]
  # Direct test of compatibility with component constants.
  if mm(L,mm(li,[[v]for v in c]))!=[[v]for v in c]:continue
  ys.append((u,c))
 Gk=mm([u for u,c in ys],ki);Gl=mm([c for u,c in ys],li);Dk=mm(Gk,list(zip(*[u for u,c in ys])));Dl=mm(Gl,list(zip(*[c for u,c in ys])))
 for i in range(48):
  for j in range(48):assert 4*Dk[i][j]==1+Dl[i][j]
 print('PASS: components',t,'transmitted degree',n,'two full characteristic polynomials, 2304 polarized Schur pairs, far triangles',32-sum(i==q for i,q in enumerate(p)),flush=True)
def double(u):return u+[x+6 for x in u]
run([7,8,6,4,3,9,2,0,1,5,11,10],[8,5,4,11,2,1,10,9,0,7,6,3],[4,9,7,6,5,3,2,11,10,1,8,0],1)
m=double([2,4,0,5,1,3]);run(m,m,double([3,5,1,4,0,2]),2)
v=[F(1,5),F(-2,5),F(2,5),F(4,5),0]
D=[[7*a*b for b in v]for a in v];assert mm(D,D)==[[7*z for z in row]for row in D]
assert all(D[i][j]*D[1][1]==D[i][1]*D[1][j]for i in range(5)for j in range(5))
print('PASS: rational synchronized rank-one recovery.')
