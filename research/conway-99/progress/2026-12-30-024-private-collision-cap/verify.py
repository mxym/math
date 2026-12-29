from itertools import product
from collections import Counter
import sys
P=[(1,t) for t in range(7)]+[(0,1)]
def d(x,y):return (x[0]*y[1]-x[1]*y[0])%7
V=list(product(range(8),range(8),range(1,7)))
def b(x,y):return x[2]*y[2]*d(P[x[0]],P[y[0]])*d(P[x[1]],P[y[1]])%7
D=[[b(x,y)for y in V]for x in V]

import itertools
def run(a,b):
 typ=[1,2];poss={(1,1):{2,4},(1,2):{1,4},(2,1):{1,4},(2,2):{4}}
 G={(a,b):[sum(1<<j for j,dd in enumerate(row)if dd in p)for row in D]for (a,b),p in poss.items()}
 hist=Counter();w={}
 def go(H,S1,S2,n1,n2):
  hist[n1,n2]+=1;w.setdefault((n1,n2),H)
  while S1:
   B=S1&-S1;i=B.bit_length()-1;S1-=B
   go(H+[i],S1&G[1,1][i],S2&G[1,2][i],n1+1,n2)
  while S2:
   B=S2&-S2;i=B.bit_length()-1;S2-=B
   go(H+[i],0,S2&G[2,2][i],n1,n2+1)
 for t in poss[a,b]:
  j=V.index((7,7,t))
  go([0,j],G[a,1][0]&G[b,1][j],G[a,2][0]&G[b,2][j],(a==1)+(b==1),(a==2)+(b==2))
 return hist,w
T=Counter();W={}
for a,b in ((1,1),(1,2),(2,2)):
 h,w=run(a,b);T+=h;W.update(w)
assert len(V)==384 and set(T)=={(i,j)for j,n in enumerate((6,5,4,3,0))for i in range(n+1)if i+j>=2}
print('envelope',[(j,max(i for i,k in T if k==j))for j in sorted({k for i,k in T})],flush=True)
print('max private marks',max(i+2*j for i,j in T),'witness',max(T,key=lambda t: t[0]+2*t[1]),flush=True)

assert max(i+2*j for i,j in T)==9
print('PASS all possible rooted partner multiplicities bounded, at most 9 marked incidences')
