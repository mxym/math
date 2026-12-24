"""Replay all five-neutral-column possibilities at a real mixed box, using the two oriented field identities."""
from itertools import combinations,combinations_with_replacement as crep,product
from fractions import Fraction as F
from collections import Counter
C=((1,0),(0,1),(3,1),(-1,4),(2,0),(5,1),(0,5),(1,5))
vp=(1,3,2,0)
ctl=Counter()
def eq(A,b):
 M=[list(map(F,[*r,w]))for r,w in zip(A,b)];j=0;n=len(A[0]);piv=[]
 for k in range(n):
  l=next((t for t in range(j,len(A))if M[t][k]),None)
  if l is None:continue
  piv.append(k);M[j],M[l]=M[l],M[j];d=M[j][k];M[j]=[v/d for v in M[j]]
  for h in range(len(A)):
   if h!=j:
    a=M[h][k];M[h]=[v-a*w for v,w in zip(M[h],M[j])]
  j+=1
 assert j==n
 if any(not any(r[:-1])and r[-1]for r in M):return 'inconsistent'
 if any(M[i][-1]<0 for i in range(j)):return 'negative'
 return 'survives'
for i in range(4):
 for z in crep(range(8),3):
  I=[i,4+vp[i],*z];N=[20 if j<4 else 24 for j in I];ctl['input']+=1
  P=[x for x in product((-1,0,1),repeat=5) if next((v for v in x if v),0)>0 and all(sum(t*C[j][u]for j,t in zip(I,x))%7==0 for u in (0,1))]
  if not {(1,0),(0,1),(1,-1),(1,1)}<={x[:2]for x in P}:continue
  ctl['footprint']+=1
  if any(all(x[j]==eps*x[k]for x in P)for j,k in combinations(range(5),2)for eps in [-1,1]):continue
  ctl['distinct']+=1
  E=[[x[j]**2 for x in P]for j in range(5)]+[[abs(x[0]*x[1])for x in P],[x[0]*x[1]for x in P]]
  for common in (8,10,12):ctl[eq(E,[*N,common,0])]+=1
assert ctl['input']==480 and ctl['footprint']==48 and ctl['distinct']==8 and ctl['survives']==0
print('PASS',dict(ctl))
