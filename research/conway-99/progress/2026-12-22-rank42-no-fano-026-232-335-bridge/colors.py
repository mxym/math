from functools import cache
from itertools import combinations,product,permutations
from collections import Counter,defaultdict
from math import gcd
I=range(4);BASE=list(product(range(2),repeat=3));grp=[]
for f,a,b in BASE:
 w=[a,1-a,2+b,3-b];grp.append(tuple(w[2:]+w[:2]if f else w));
C0=[v for v in product((-1,0),repeat=4)if v[0]+v[1]==v[2]+v[3]];CP=[v for v in product((-1,0,1),repeat=4)if 1 in v and v[0]+v[1]==v[2]+v[3]]
def canon(cp):return min(tuple(sorted(tuple(v[i]for i in g)for v in cp))for g in grp)
def enum():
 P=set()
 def rec(S,V):
  if len(S)==4:P.add(canon(V));return
  i=next(j for j in I if j not in S)
  for v in CP:
   W={j for j in I if v[j]==1}
   if i not in W or S&W:continue
   rec(S|W,V+[v])
 rec(set(),[]);print('positive masks',len(P),flush=True)
 out=set()
 for N,a,b in [(72,24,12),(72,17,19),(86,24,19)]:
  p=(N-70)//2
  for x,y in ((a,b),(b,a)):
   G=[[35,p,x,y],[p,35,y,x],[x,y,35,p],[y,x,p,35]]
   for CP0 in P:
    X=Counter(CP0);G0=lambda i,j:G[i][j]-sum(v[i]*v[j]for v in CP0);common=G0(0,1)
    if G0(2,3)!=common:continue
    X[-1,-1,-1,-1]=common
    for i,j in product(range(2),range(2,4)):
     z=tuple(-int(k in (i,j))for k in I);X[z]=G0(i,j)-common
    X[(0,)*4]=99-sum(X.values())
    if min(X.values())<0:continue
    if any(sum(n*v[i]for v,n in X.items())!=-33 for i in I):continue
    if any(sum(n*v[i]*v[j] for v,n in X.items())!=G[i][j]for i in I for j in I):continue
    key=min(tuple(sorted((tuple(v[i]for i in g),n)for v,n in X.items()if n))for g in grp)
    out.add(key)
 return sorted(out)

