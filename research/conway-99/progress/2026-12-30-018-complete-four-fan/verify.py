"""Arithmetic of the shared 018 complete-four-star proof."""
from itertools import combinations,product
from math import comb
D={0,2,4,6};M={v^1 for v in D};U=set(range(14))-D-M
L=[set(e) for e in combinations(range(14),2) if e[1]!=(e[0]^1)]
assert len(L)==84
get=lambda pred:sum(pred(s)for s in L)
assert (get(lambda s:len(s&D)==2),get(lambda s:len(s&D)==1),get(lambda s:s<=U),get(lambda s:bool(s&D) and bool(s&M)))==(6,36,12,12)
for y in (0,1,2):
 assert (4-2*y)+2*(4+y)==12 and y+4-2*y+4+y==8
def minimum(q,n):
 dp={(0,0)}
 for _ in range(n):
  dp={(v+i,t+comb(i,2))for v,t in dp for i in range(q-v+1)}
 return min(t for v,t in dp if v==q)
got={}
for m in (6,7):
 for y in (0,1):
  # exceptional singleton can be omitted by no other mother
  om=minimum(2*(m-y),6-y)
  got[m,y]=(m-1)*y+om+max(0,5*m-24-2*y)
assert got=={(6,0):12,(6,1):14,(7,0):21,(7,1):24}
A=[[3*(i==j)+1 for j in range(7)]for i in range(7)]
for i in range(7):
 v=next(r for r in range(i,7)if A[r][i]%7);A[i],A[v]=A[v],A[i]
 a=pow(A[i][i],-1,7);A[i]=[x*a%7 for x in A[i]]
 for j in range(7):
  if j!=i:
   h=A[j][i];A[j]=[(x-h*t)%7 for x,t in zip(A[j],A[i])]
assert A==[[int(i==j)for i in range(7)]for j in range(7)]
print('PASS: 84 exterior tips; 6/36/12/12 labels; acute-8 lower demands',got,'rank7')
