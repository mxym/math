from itertools import combinations,combinations_with_replacement
from math import comb
T=list(combinations_with_replacement(range(3),2));count=0
for k in (2,3,4,5):
 for mats in combinations_with_replacement(T,7):
  if sum(x+y for x,y in mats)!=4*k:continue
  d=sum((x==2)+(y==2) for x,y in mats);u=sum(x==y==0 for x,y in mats);both=sum(x*y>0 for x,y in mats)
  for h in range(comb(k,2)+1):
   b=d-2*h
   if not 0<=b<=comb(k,2)-h:continue
   e=sum(x*y for x,y in mats)-comb(k,2)+h+(k-2)*d-sum((x==2)*y+(y==2)*x for x,y in mats)+sum(x==y==2 for x,y in mats)+(k==2)*d
   assert both==4*k-d-7+u and e==[h+u,2+h+u,3+b+3*h+u,3+2*b+5*h+u][k-2];count+=1
# m_AB=2: free tips 0,1 linked to A; 2,3 linked to B; 4,5 form a mate.
F=[set(t)for t in combinations(range(6),4) if not {4,5}<=set(t)]
H=[t for t in F if {0,1}<=t and {2,3}<=t];assert len(H)==1 and all(len(H[0]&t)>=3 for t in F if t!=H[0])
# m_AB=1: every red third with two positive-edge purchases picks 2 of 3 from either colour.
C=[set(t)for t in combinations(range(6),4)if len({0,1,2}&set(t))==2]
assert len(C)==9 and all(len(a&b)>=2 for a,b in combinations(C,2))
print('PASS',count,'load/strong cells;',len(F),'one-edge fixed pair selections;',len(C),'zero-edge fixed pair selections')
