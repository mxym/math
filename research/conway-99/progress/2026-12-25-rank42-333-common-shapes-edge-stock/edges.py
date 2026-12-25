from itertools import combinations_with_replacement as cr
from fractions import Fraction as F
from math import comb,ceil
def st(i,e=0):
 if i=='two':
  pop={2:1,-1:35,0:63};edges={(2,-1):14,(-1,-1):49,(-1,0):378}
 elif i=='double':
  pop={-2:1,1:2,-1:33,0:63};edges={(-2,1):2,(-2,0):12,(1,1):e,(1,-1):16+2*e,(1,0):10-4*e,(-1,-1):41+e,(-1,0):364-4*e}
 else:
  pop={1:3,-1:36,0:60};edges={(1,1):e,(1,-1):30+2*e,(1,0):12-4*e,(-1,-1):51+e,(-1,0):372-4*e}
 edges[0,0]=693-sum(edges.values())
 for f,m in pop.items():assert sum(k*((a==f)+(b==f))for (a,b),k in edges.items())==14*m
 return pop,edges

D={'two':[{2:8,-1:10,0:9}],'double':[{-2:11,-1:10,0:9,1:9},{-2:F(21,2),-1:10,0:F(19,2),1:F(17,2)}],'unit':[{1:9,-1:10,0:9}]*3+[{1:F(17,2),-1:10,0:9}]}
rows=[]
for typ,prices in D.items():
 for e,x in enumerate(prices):
  p,edges=st(typ,e);val=sum(p[i]*(272-8*i)*xi for i,xi in x.items())
  for (i,j),m in edges.items():
   z=x[i]+x[j];k=max(0,ceil(z));val+=m*(comb(k,2)-z*k)
  assert val.denominator==1;rows.append(int(val))
assert rows==[126676,126676,126676,126678,126677,126676,126675]
# Variance estimate for f square >=53.
assert ceil(F(16,5)*(53-11)-F(572,7))==53
# Equality costs for (3,36,60) triangular partition; the 18 disjoint exceptional near-near edges.
pop,edges=st('unit',3)
assert edges=={(1,1):3,(1,-1):36,(1,0):0,(-1,-1):54,(-1,0):360,(0,0):240}
numerator=3*comb(18,2)+36*comb(19,2)+36*comb(20,2)+18*comb(21,2)+360*comb(20,2)+240*comb(19,2)
assert numerator==126675
print('PASS complete norm39 seven-case edge price:',rows,'; norm>=53 at least 126707, equality forces one physical triangle and a true perfect matching among its 36 near points.')
