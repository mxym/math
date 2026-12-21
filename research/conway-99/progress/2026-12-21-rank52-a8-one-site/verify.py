from math import comb,gcd
from collections import defaultdict
from functools import reduce
from itertools import product
N=18
F=[0,1,2,3,4]
def conv(P,Q):
 R=[0]*(N+1)
 for i,x in enumerate(P):
  if x:
   for j,y in enumerate(Q[:N+1-i]):
    if y:R[i+j]+=x*y
 return R
def bc(e,k):
 if e>=0:return (-1)**k*comb(e,k) if e>=k else 0
 return comb(-e+k-1,k)
def ete(j):
 R=[1]+[0]*N
 for n in range(1,N+1):
  e=30+4*j+(30-4*j if n%7==0 else 0)
  Q=[0]*(N+1)
  for k in range(N//n+1): Q[n*k]=bc(e,k)
  R=conv(R,Q)
 return [0]*(10-j)+R[:N+1-(10-j)]
basis=[ete(k)for k in range(1,-6,-1)]
rows={}
for i in range(9,17):
 u=[int(j==i)for j in range(9,17)]
 for j in range(9,min(i,15)):
  for r in range(9,17):u[r-9]-=basis[j-9][i]*rows[j][r-9]
 rows[i]=u
 print("inverse",i,tuple(u))
BASE=7
def cubic(k,D=7):
 z={(0,0):(1,0)}
 for _ in range(9):
  zz=defaultdict(lambda:[0,0])
  for (m,l),(num,w) in z.items():
   for n in range(-D,D+2):
    l2=l+n*(n-1)//2
    if l2>D:continue
    ts=zz[m+n,l2];ts[0]+=num;ts[1]+=w+num*(9*n-k)**3
  z=zz
 return [z[k,l][1]for l in range(D+1)]
BC={a:cubic(4*a%9)for a in range(1,5)}
DC={a:cubic(7*a%9)for a in range(1,5)}
for a in BC: print('b',a,BC[a],'d',DC[a])
PS={1:[23,25,27,29,31],2:[22,26,32,34,36],3:[33,35,37,39,41],4:[44,46,48,50,52]}
def chart(i):
 w={}
 for a,L in PS.items():
  for t in L:
   n=(t+[0,1,-4,-9,-18][a])//2
   if n>i: continue
   w[a,t]=sum(rows[i][m-9]*BC[a][m-n]for m in range(max(n,9),i+1))
 w={k:m for k,m in w.items()if m}
 gg=reduce(gcd,w.values())
 print('row',i,'gcd',gg,{''.join(map(str,k)):m//gg for k,m in w.items()})
 assert gg==4536 and list(m//gg for m in w.values())==expected[i]
 print('dual factor', i, 7**(2*i-25)*DC[4][0]//gg if i in (14,15) else '')
expected={
14:[221,39,5,-8330,-676,-1,468,81,9,-60,-5],
15:[117,75,19,5,-450,-280,-15,-1,306,162,45,9,-140,-40,-5],
16:[-1105,-855,-181,-51,5,3904,2720,145,-1,-1,-3105,-1800,-450,-81,9,1509,410,30,-5]
}
for i in [14,15,16]: chart(i)

