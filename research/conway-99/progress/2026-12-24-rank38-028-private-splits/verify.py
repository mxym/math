from itertools import combinations,product
from functools import lru_cache
@lru_cache(None)
def ps(n):
 v=set()
 for p in range(1,n):
  P=list(range(p));N=list(range(p,n));E=[(x,y)for x in P for y in N]
  for s in range(1<<len(E)):
   adj=[set()for _ in range(n)]
   for j,(x,y)in enumerate(E):
    if s>>j&1:adj[x].add(y);adj[y].add(x)
   if any(len(adj[i]&adj[j])>2 for i,j in combinations(range(n),2)):continue
   K=[4-len(a)for a in adj]
   if min(K)<0:continue
   v.add((sum(K),sum(x*(x-1)//2 for x in K)))
 return v
def powset(vals,n,ub):
 S={(0,0)}
 for _ in range(n):S={(a+c,b+d)for a,b in S for c,d in vals if a+c<=ub and b+d<=112}
 return S
for j,P,N in ((0,0,0),(1,1,0),(2,1,1)):
 M=14-j;low=min(a for a,b in ps(4+j));zero=71+3*j
 valid=[]
 for k in range(max(1,zero//(4+j)-6),zero//(4+j)+1):
  pp=powset(ps(4+j),k,140)
  vv=powset([(i,i*(i-1)//2)for i in range(2*M//5+1)],zero-(4+j)*k,10*M-low*k)
  vals=set()
  for e in range(20):
   g=e+4*(P-N)
   W=10*M-2*(e+g);t=M*(M-7)+12*P-16*N-e-8*g
   for s2 in range(min(t,e*(e-1)//2+g*(g-1)//2)+1):
    if any((W-a,t-s2-b)in vv for a,b in pp):vals.add(e)
  if vals:valid.append(k)
 assert max(valid)==(15,9,11)[j],(j,valid)
print('PASS: 028 private graphs and physical height budgets give j=0,1,2 caps 15,9,11.')

from itertools import product
from collections import Counter
import time
def graph(diag, ss=4):
 n=len(diag)
 P=[x for x in product(range(7),repeat=n) if next((i for i in x if i),9)<=3 and sum(a*v*v for a,v in zip(diag,x))%7==ss]
 def dp(x,y):return sum(a*b*c for a,b,c in zip(diag,x,y))%7
 A=[0]*len(P);B=[0]*len(P)
 for i,x in enumerate(P):
  for j,y in enumerate(P[:i]):
   h=dp(x,y)
   if h in (0,1,6):
    A[i]|=1<<j;A[j]|=1<<i
    if h:B[i]|=1<<j;B[j]|=1<<i
 return P,A,B
P,A,B=graph((1,1,1,3))
best=Counter();prof=Counter();bx={};ncl=0
def go(L,C,used,e):
 global ncl
 n=len(L);best[n]=max(best[n],e);best[-n]=min(best.get(-n,100),e);prof[n]+=1
 if not C:ncl+=1
 while C:
  b=C&-C;C-=b;j=b.bit_length()-1
  go(L+(j,),C&A[j],used|b,e+(B[j]&used).bit_count())
go((0,),A[0],1,0)
assert len(P)==175 and max(best)==8
assert [best[i]for i in range(1,9)]==[0,1,3,6,10,12,15,20]
assert [best[-i]for i in range(1,9)]==[0,0,0,2,4,8,15,20]
assert [prof[i]for i in range(1,9)]==[1,84,1722,10948,21483,13944,3920,336]
print('PASS: all rank38 nonnative 028 split families have at most eight sources and at most 20 real boxes.')
