"""A real ternary equation on every host of high degree at least 32; standard library."""
from math import lcm,isqrt,prod
def types(n):
 T=sorted([(j,'A'+str(j),j+1,j+1)for j in range(1,n+1)]+[(j,'D'+str(j),4,(4 if j%2 else 2))for j in range(4,n+1)]+[(6,'E6',3,3),(7,'E7',2,2),(8,'E8',1,1)])
 def f(left,off):
  if left==0:yield []
  for i in range(off,len(T)):
   if T[i][0]>left:break
   for t in f(left-T[i][0],i):yield [T[i]]+t
 yield from f(n,0)
def bipbound(n):
 best=0
 for a in range(1,n):
  b=n-a
  for m in range(a*b+1):
   q,r=divmod(m,b);s,t=divmod(m,a)
   if r*(q+1)*q+(b-r)*q*(q-1)<=a*(a-1) and t*(s+1)*s+(a-t)*s*(s-1)<=b*(b-1):best=max(best,m)
 return best

from functools import lru_cache
from collections import Counter
from math import isqrt,prod
@lru_cache(None)
def acap(n,k):
 m=0;g=3**k
 for a in range(1,(n+1)//2+1):
  b=n+1-a
  for u in range(a*b+1):
   h,r=divmod(u,b);q,s=divmod(u,a)
   if r*(h+1)*h+(b-r)*h*(h-1)<=g*a*(a-1) and s*(q+1)*q+(a-s)*q*(q-1)<=g*b*(b-1):m=max(m,u)
 return m
@lru_cache(None)
def dcap(n,k):
 m=0;g=3**k
 for a in range(n):
  b=n-a
  for u in range(n-1,n*(n-1)//2+1): # underlying simple edges, coarse connected condition
   if not b:continue
   q,r=divmod(2*u-a,b)
   if q<2 or q>n-1 or q==n-1 and r:continue
   if r*(q+1)*q+(b-r)*q*(q-1)>g*n*(n-1):continue
   m=max(m,u+(min(a,b)if k==0 else a))
 return m
@lru_cache(None)
def ccap(name,k):
 if name[0]=='A':return acap(int(name[1:]),k)
 if name[0]=='D':return 5 if name=='D4' and k==0 else dcap(int(name[1:]),k)
 n=int(name[1:]);return {6:11,7:15,8:36}[n]if not k else n*(n+1)//2
def chi(a,p):
 return 0 if not a%p else 1 if pow(a%p,(p-1)//2,p)==1 else -1
def cvol(T,p):
 # determinant character of nondegenerate quotient of reduced ADE bilinear space
 r=1
 for n,name,det,exp in T:
  if det%p:r*=det
  elif name[0]=='A':r*=n
  elif name=='E6'and p==3:r*=4  # D5 principal minor determinant four
  else:assert False
 return chi(r,p)
def ptest(T,p,k):
 names=[a[1]for a in T];s=sum(a[2]%p==0 for a in T);rank=20-s;d=21-2*k if p==3 else 20
 # station genuine 2D nonsingular 7 residual determinant QR => main20 det nonQR, E3 descends through k hyperbolic planes
 ambient=-1*(-1)**k if p==3 else -1
 force=('A2'in names)if p==3 else ('A6'in names)
 if rank>d-2*force:return False
 if rank==d and cvol(T,p)!=ambient:return False
 if force and rank==d-2 and cvol(T,p)!=ambient*chi(-1,p):return False
 return True

from fractions import Fraction as Fr
GH=[1,1,Fr(4,3),2,4,8,Fr(64,3),64,256]
def paramt(T,p,k):
 names=[a[1]for a in T];s=sum(a[2]%p==0 for a in T);rank=sum(a[0]for a in T)-s;d=21-2*k if p==3 else 20
 ambient=-1*(-1)**k if p==3 else -1;force=('A2'in names)if p==3 else ('A6'in names)
 if rank>d-2*force:return False
 if rank==d and cvol(T,p)!=ambient:return False
 if force and rank==d-2 and cvol(T,p)!=ambient*chi(-1,p):return False
 return True
def ccap2(t,k):
 if k==0 and t=='E8':return 17
 if k==1 and t=='A10':return 20
 if k==1 and t=='E6':return 14
 if k==2 and t=='E6':return 16
 return ccap(t,k)

from math import gcd,lcm
def factors(n):
 r=Counter();i=2
 while i*i<=n:
  while n%i==0:n//=i;r[i]+=1
  i+=1
 if n!=1:r[n]+=1
 return r
def factors_H(t):
 # invariant elementary cyclic p-powers of H*/H; D_even gives two cyclic 2 factors
 P={}
 for n,name,d,x in t:
  for v in ([2,2]if d==4 and x==2 else [d]):
   for p,o in factors(v).items():P.setdefault(p,[]).append(o)
 return P


def primitivebound(T,k,goal,d):
 D=Fr(21**d*prod(y[2]for y in T),147)
 if D*GH[d]<22**d:return ()
 assert D*GH[d]<4*22**d
 if len(factors_H(T).get(2,()))>d:return ()
 return (1,)

EX=[0,0,1,3,4,6,7,9,11,13,16,18,21,24,27,30,33,36,39,42,46]
ccap0=ccap2
def ccap2(t,k):
 if k==0 and t[0]=='D':
  n=int(t[1:]);return min(ccap0(t,0),max(EX[n-a]+a+min(a,n-a)for a in range(n)))
 if k==0 and t=='E7':return 14
 return ccap0(t,k)

from collections import defaultdict
his=Counter();idx=Counter();Dmax=Counter();last=[]
for r in range(1,20):
 d=22-r
 for T in types(r):
  tags=tuple(row[1]for row in T)
  if sum(ccap2(t,0)for t in tags)<32 or not paramt(T,3,0)or not paramt(T,7,0):continue
  his[r]+=1;assert d<=8
  P=factors_H(T);D=Fr(21**d*prod(z[2]for z in T),147)
  if D.denominator!=1:continue
  Dmax[r]=max(Dmax[r],int(D))
  # Hermite + lattice index and p lengths in primitive gluing
  J=primitivebound(T,0,32,d)
  if not J:continue
  idx[r]+=1;last.append((r,tags,J));assert J==(1,)
  print('last',r,tags,'det',int(D),'D2-length',len(P.get(2,())))
  assert r==18 and int(D)==63504 and len(P[2])==4
print('population/modulus profiles',sorted(his.items()),'Dmax',sorted(Dmax.items()),'last',sorted(idx.items()))
assert len(last)==2 and {tags for _,tags,_ in last}=={('A1','A1','A1','A1','E6','E8'),('A1','A1','A2','E7','E7')}

assert 11**4<=4*3969<12**4
assert 2*3969<9**3*11
assert 11*2<25 and 11*2>16
# u,v norm11 with |(u,v)|=5 force norm12, forbidden.
assert 11+11-2*5==12
import itertools
from itertools import combinations,product
from functools import lru_cache
from collections import Counter
def tobits(it):
 r=0
 for i in it:r|=1<<i
 return r
def bititer(x):
 while x:
  f=x&-x;yield f.bit_length()-1;x^=f
E=[]
for i,j in combinations(range(8),2):
 for a,b in product((-2,2),repeat=2):
  v=[0]*8;v[i]=a;v[j]=b;E.append(tuple(v))
for a in product((-1,1),repeat=8):
 if a.count(-1)%2==0:E.append(a)
v0=E[0];E=[v for v in E if sum(a*b for a,b in zip(v,v0))==0]
n=len(E);idx={a:i for i,a in enumerate(E)};IP=[[sum(x*y for x,y in zip(a,b))//4 for b in E]for a in E];assert n==126
ref=[[idx[tuple(y-IP[i][j]*x for x,y in zip(a,b))]for j,b in enumerate(E)]for i,a in enumerate(E)]
G=[tobits(j for j,v in enumerate(row)if v in(0,1))for row in IP];F=[tobits(j for j,v in enumerate(row)if v==1)for row in IP];Z=[tobits(j for j,v in enumerate(row)if v==0)for row in IP];ALL=(1<<n)-1
def orbitreps(C,st):
 S=set(bititer(C));rr=[]
 while S:
  seed=min(S);S.remove(seed);q=[seed];rr.append(seed)
  while q:
   k=q.pop()
   for r in st:
    x=ref[r][k]
    if x in S:q.append(x);S.remove(x)
 return rr
seeds={}
def maxclqprefix(S,C,st):
 if len(S)>=2:seeds.setdefault(len(S),[]).append(tuple(S))
 for i in orbitreps(C,st):
  maxclqprefix(S+[i], C&F[i], [r for r in st if IP[r][i]==0])
maxclqprefix([0],F[0],list(bititer(Z[0])));print('maximal clique seed orbits upper census:',{k:len(v)for k,v in seeds.items()},flush=True)
ID={};ells=[]
ss=[[ID.setdefault(tuple(x+y for x,y in zip(a,b)),len(ID))for b in E]for a in E]
par=[[]for _ in ID]
for i in range(n):
 for j in range(i):
  if IP[i][j] in(0,1):par[ss[i][j]].append((i,j))
@lru_cache(None)
def fourterm(a,b):
 # conflicts (i,j) which cannot both be selected once a,b selected, due any pair-sum relation
 R=par[ss[a][b]].copy()
 t=tuple(x-y for x,y in zip(E[a],E[b]))
 for i,d in enumerate(E):
  x=idx.get(tuple(z-y for z,y in zip(d,t)))
  if x is not None:R.append((i,x))
 return [(i,j)for i,j in R if min(i,j)>=0 and len({a,b,i,j})==4 and IP[i][j]>=0]
def solve(S,TARGET):
 common=ALL;adj=ALL
 for a in S:common&=G[a];adj&=F[a]
 C=common&~adj;G0=G.copy()
 def step(k,u):
  for i,j in fourterm(*sorted((k,u))):
   G0[i]&=~(1<<j);G0[j]&=~(1<<i)
 for a,b in combinations(S,2):step(a,b)
 for a in S:C&=G0[a]
 cnt=0
 def dfs(s,C,g):
  nonlocal cnt;cnt+=1
  if len(s)>=TARGET:return True
  if C.bit_count()+len(s)<TARGET:return False
  col=[];ords=[];X=C;i=0
  while X:
   i+=1;Q=X
   while Q:
    f=Q&-Q;v=f.bit_length()-1;X^=f;Q&=~f&~g[v];col.append(i);ords.append(v)
  for v,b in reversed(list(zip(ords,col))):
   if b+len(s)<TARGET:return False
   N=C&g[v];C^=1<<v
   if N.bit_count()+1+len(s)<TARGET:continue
   gp=g.copy()
   for a in s:
    for i,j in fourterm(*sorted((a,v))):
     gp[i]&=~(1<<j);gp[j]&=~(1<<i)
   for a in s:N&=gp[a]
   N&=gp[v]
   if dfs(s+(v,),N,gp):return True
  return False
 res=dfs(S,C,G0);print('seed',S,'possible',res,'nodes',cnt,flush=True);return res
for k,ss0 in seeds.items():
 for S in ss0:
  assert not solve(S,15)

print("No high degree 32 when the ternary kernel is zero.")