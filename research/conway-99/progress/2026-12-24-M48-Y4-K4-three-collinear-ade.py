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
n=len(E);idx={a:i for i,a in enumerate(E)};IP=[[sum(x*y for x,y in zip(a,b))//4 for b in E]for a in E];assert n==240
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

def mx(M,q,k):
 st=list(bititer(M));v=st[0];seedz=[]
 def rec(S,C,R):
  if len(S)>=2:seedz.append(S)
  for j in orbitreps(C,R):rec(S+(j,),C&F[j],[t for t in R if IP[t][j]==0])
 rec((v,),F[v]&M,[r for r in st if IP[r][v]==0])
 ps=[[tuple(x+y for x,y in zip(a,b))for a in E]for b in E];id0={}
 ps=[[id0.setdefault(p,len(id0))for p in row]for row in ps];from collections import Counter
 dq=[[tuple(x-y for x,y in zip(a,b))for b in E]for a in E]
 dd={};dl=[[dd.setdefault(min(t,tuple(-x for x in t)),len(dd))for t in row]for row in dq]
 for S in seedz:
  N=M;A=M
  for v in S:N&=G[v];A&=F[v]
  N&=~A
  U=Counter(ps[u][v]for u,v in combinations(S,2));D=Counter(dl[u][v]for u,v in combinations(S,2)if IP[u][v]==1);hits=0
  if max(D.values(),default=0)>2*k:continue
  def dfs(S,N):
   nonlocal hits;hits+=1
   if len(S)>=q:return True
   pos=[];c=[];W=N;u=0
   while W:
    W0=W;u+=1
    while W0:
     a=W0&-W0;k=a.bit_length()-1;W^=a;W0&=(~a)&~G[k];pos.append(k);c.append(u)
   for v,b in reversed(list(zip(pos,c))):
    if len(S)+b<q:return False
    N^=1<<v;J=[ps[v][i]for i in S]
    ds=[dl[v][i]for i in S if IP[i][v]==1]
    if any(U[j]==(3 if k==1 else 5) for j in J)or any(D[j]==2*k for j in ds):continue
    for j in ds:D[j]+=1
    for j in J:U[j]+=1
    if dfs(S+(v,),N&G[v]):return True
    for j in J:U[j]-=1
    for j in ds:D[j]-=1
   return False
  if dfs(S,N):print('potential',q,S,hits,flush=True);return True
  print('root count, target, seed, nodes',len(st),q,len(S),hits,flush=True)


q=next(bititer(F[0]));E6M=Z[0]&Z[q];assert E6M.bit_count()==72
assert not mx(E6M,17,2)
assert not mx(ALL,36,2)

"""Rational ADE and complement determinant screen for 43 actual high partners."""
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
 m=0;g=(2 if k==1 else 4)
 for a in range(1,(n+1)//2+1):
  b=n+1-a
  for u in range(a*b+1):
   h,r=divmod(u,b);q,s=divmod(u,a)
   if r*(h+1)*h+(b-r)*h*(h-1)<=g*a*(a-1) and s*(q+1)*q+(a-s)*q*(q-1)<=g*b*(b-1):m=max(m,u)
 return m
@lru_cache(None)
def dcap(n,k):
 m=0;g=(2 if k==1 else 4)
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
 if k==1 and t=="E8":return 31
 if k==2 and t=="E8":return 35
 if k==1 and t=="E7":return 22
 if k==0 and t=='E8':return 17
 if k==1 and t=='E6':return 14
 if k==2 and t=='E6':return 16
 return ccap(t,k)


from math import ceil,gamma,pi,factorial
def bi(d):
 m=(d+3)//2
 return (Fr(2000,3141)**d*factorial(d//2+1)**2) if not d%2 else Fr(2**d)*Fr(factorial(2*m),4**m*factorial(m))**2/Fr(3141,1000)**(d-1)

for k in (1,2):
 for target in (41,42):
  hist=Counter();fine=Counter();rest=[]
  for r in range(1,20):
   d=22-r
   for T in types(r):
    if not paramt(T,3,k)or not paramt(T,7,k)or sum(ccap2(z[1],k)for z in T)<target:continue
    hist[r]+=1
    Hdet=prod(z[2]for z in T);D=Fr(21**d*Hdet,(49*3**(1+2*k)))
    # effective min22, no24; power Blichfeldt's corrected not exact when d>8, use weak upper gamma^d <= (4/pi)^d Gamma(1+d/2)^2
    gh=GH[d]if d<len(GH)else bi(d)
    if d in (9,10):
     num={9:6010,10:5954}[d];gh=min(gh,Fr(4**d*num*num,100000**2))
    if D*gh<22**d:continue
    s2=sum(2 if typ.startswith('D')and dim%2==0 else int(det%2==0)for dim,typ,det,_ in T)
    # each even index in saturation abates length by at most 2, j>=2^ceil((s2-d)/2)
    j=2**max(0,(s2-d+1)//2)
    if D*gh<22**d*j*j:continue
    fine[r]+=1;rest.append((r,tuple(z[1]for z in T)))
  print('rank tests',k,target,len(rest),rest,flush=True)
  assert not rest if target==42 or k==2 else rest==[(14,('A1','D5','E8')),(18,('A1','A1','A1','A1','A2','A2','A2','E8'))]


assert rest==[]
