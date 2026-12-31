from math import comb
from itertools import product,combinations
from collections import Counter
# order P,Q,U,V,Z,Y. No choices of an actual local graph are inputs.
M=((0,4,0,0,2,8),(4,0,0,0,2,8),(0,0,0,0,0,14),(0,0,0,0,6,8),(1,1,0,3,1,8),(1,1,2,1,2,7))
n=(7,7,8,7,14,56)
assert sum(n)==99 and all(sum(q)==14 for q in M)
assert all(n[i]*M[i][j]==n[j]*M[j][i] for i in range(6)for j in range(6))
for a,b in ((1,0),(0,1)):
 v=(-a,-b,-2,1,-2,0)
 assert [sum(x*y for x,y in zip(row,v)) for row in M]==[-4*y-8 for y in v]
 assert sum(s*x for s,x in zip(n,v))==-44 and sum(s*(x%2) for s,x in zip(n,v))==14
 assert sum(s*(x==-2)for s,x in zip(n,v))==22
active=[]
for t in range(8):
 l=7-t
 if 2*comb(t,2)<2*l:continue
 cap=2*comb(l,2)
 if l==1 and cap<4 or l==2 and cap<6:continue
 if l==3:
  assert cap==6
  for h in (0,1):
   if 6+h>cap:continue
   assert h==0
   assert all(len(set(u)&set(v))==2 for u,v in combinations(combinations(range(4),3),2))
  continue
 active.append(t)
assert active==[7]
print('PASS: exact two-shore six-part quotient, seven depleted sign counts; single t=7 conditional integer solution orbit.')
