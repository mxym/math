"""Weyl-stabilizer coverage of full E7/E8: no acute 23/32-point family with all two-root sum classes of size at most three."""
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

def mx(M,q):
 st=list(bititer(M));v=st[0];seedz=[]
 def rec(S,C,R):
  if len(S)>=2:seedz.append(S)
  for j in orbitreps(C,R):rec(S+(j,),C&F[j],[t for t in R if IP[t][j]==0])
 rec((v,),F[v]&M,[r for r in st if IP[r][v]==0])
 ps=[[tuple(x+y for x,y in zip(a,b))for a in E]for b in E];id0={}
 ps=[[id0.setdefault(p,len(id0))for p in row]for row in ps];from collections import Counter
 for S in seedz:
  N=M;A=M
  for v in S:N&=G[v];A&=F[v]
  N&=~A
  U=Counter(ps[u][v]for u,v in combinations(S,2));hits=0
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
    if any(U[j]==3 for j in J):continue
    for j in J:U[j]+=1
    if dfs(S+(v,),N&G[v]):return True
    for j in J:U[j]-=1
   return False
  assert not dfs(S,N),(len(st),q,S)
  print('ambient, target, seed, nodes',len(st),q,len(S),hits,flush=True)
mx(Z[0],23)
mx(ALL,32)
