from fractions import Fraction as F
from itertools import combinations
from math import comb,ceil
for m in [2,3,4]:
 for e in range(5):
  for w in range(2):
   const=11*m*m+2*(-44*m-2*m*e)*(-1)+3*(-11*m) +2*(154-2*e)-2*(110-e-w)-2*88
   assert const==11*m*m+55*m-88+(4*m-2)*e+2*w
   if m==2:
    const=4*11*m*m-4*(-44*m-2*m*e)+6*(-11*m)+2*(154-2*e)-2*(110-e-w)-2*88
    for r in range(1,53):
     assert 4*(104-2*r)-const==108-8*r-14*e-2*w
for m,expect in [(3,28),(4,56)]:
 pairs=list(combinations(range(m),2)); costs=[]
 for mask in range(1<<len(pairs)):
  es=set(pair for j,pair in enumerate(pairs)if mask>>j&1)
  adj=[set(j for j in range(m)if tuple(sorted((i,j))) in es) for i in range(m)]
  if any(adj[i]&adj[j] for i,j in es):continue
  costs.append(sum(8 if (i,j)in es else 12 if adj[i]&adj[j]else 10 for i,j in pairs))
 assert min(costs)==expect
 assert 26*m*m-2*expect<11*m*m+55*m-88+(4*m-2)*(m==3)
caps=[3,2,2,1,1];stocks=[]
for e in range(5):
 for w in range(min(1,e//2)+1):
  k=e-2*w
  edges=[(2*i,2*i+1)for i in range(k)]+([(2*k,2*k+1),(2*k+1,2*k+2)]if w else [])
  p=sum(F(1,caps[sum(not set(d).intersection(u)for u in edges)])for d in combinations(range(13),2));stocks.append(p)
  assert p>=26+F(37,6)*e-F(3,2)*w
assert stocks==[26,F(211,6),F(115,3),F(221,6),F(99,2),F(158,3),66,F(131,2)]
assert ceil(52*84912+F(37,6)*99343)==5028040
print('PASS: two integer pin identities; 8/64 labeled tight-edge graphs; eight 78-deletion ledgers; 5,028,040 distinct eleven-sets.')
