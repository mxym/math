"""Conway 99: rank-free cross-wing bad reflection budget. Python standard library."""
from itertools import combinations, product
from collections import Counter
def match(a):
 if not a: yield (); return
 for i in range(1,len(a)):
  for v in match(a[1:i]+a[i+1:]):yield ((a[0],a[i]),)+v
ms=list(match(tuple(range(6))))
def tip_pair(m,word,sign):
 return {tuple(2*i+(((word>>i)&1)^sign) for i in edge) for edge in m}
def rerun():
 # Quotient the first source's positive and negative matchings simultaneously by S6:
 # orbits of ordered matching pairs distinguished by cycle lengths of their union.
 A=ms[0];R={}
 for B in ms:
  R.setdefault(len(set(B)&set(A)), B)
 assert set(R)=={0,1,3}
 rows=set()
 for B in R.values():
  first=(tip_pair(A,0,0),tip_pair(B,0,1))
  for word in range(64):
   d=word.bit_count()
   for M,N in product(ms,repeat=2):
    second=(tip_pair(M,word,0),tip_pair(N,word,1))
    ij=[[len(x&y) for y in second] for x in first]
    I=ij[0][0]+ij[1][1];J=ij[0][1]+ij[1][0]
    if I and J and any(t>1 for row in ij for t in row):continue
    r=3-d+I-J
    if r>=0:rows.add((r,d,I,J))
 bad=sorted((r,d,I,J) for r,d,I,J in rows if J and 2<=r<=5)
 assert bad==[(2,2,2,1)],bad
 print("opposite-sign survivors at products 2..5:",bad)
 # All integer cases of positive-point budgets, counted by isolated singletons and two-point components.
 for s,want in [(27,0),(29,1),(31,2),(33,4)]:
  p=(s-23)//2
  mx=max(e*(t+e-1) for e in range(p//2+1) for t in range(p-2*e+1))
  assert mx==want
  print("cost",s,"charge-two cap",mx)
 for m in product(range(3),repeat=3):
  # Triangle-free high pairs, and high edges between each pair of classes form a matching.
  pts=[(i,j) for i in range(3) for j in range(m[i])]
  edges=[(a,b) for a,b in combinations(pts,2) if a[0]!=b[0]]
  lo=len(edges)
  for h in range(1<<len(edges)):
   high=set(e for j,e in enumerate(edges) if h>>j&1)
   if any(c>1 for c in Counter((x,y[0]) for a,b in high for x,y in [(a,b),(b,a)]).values()):continue
   if any((a,b) in high and (b,c) in high and (a,c) in high for a,b,c in combinations(pts,3)):continue
   lo=min(lo,len(edges)-len(high))
  assert lo>=max(0,sum(m)-2,2*sum(m)-6)
 print("PASS: all 27 triangle inventories; distinct multiplicity prices 0,1,2,4")
if __name__=="__main__":rerun()

