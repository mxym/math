from itertools import combinations,product
from collections import Counter
P=range(4);A=range(5);keys=list(combinations(P,2));all3=set(combinations(A,3))
# With one old positive edge the two three-centres have a universal true charge-two cost.
assert 243-9*9+2*9*9-28*7-14*(1+3+3)==30
assert 30+23-2*(2*7+2*2)==17<21
assert 30+23+2*(-2*7+2*2)==33
# Necessity exhausts all positive-evidence options on the five old isolates.
cases=Counter()
for r,s in product(range(2),repeat=2):
 for a,b in product(combinations(A,3-r),combinations(A,3-s)):
  X,Y=map(set,(a,b))
  if X|Y!=set(A):continue
  k=2-len(X&Y);eps=(len(X-Y),len(Y-X))
  cases[tuple(sorted((r,s))),k,tuple(sorted(eps))]+=1
assert set(cases)=={((0,0),1,(2,2)),((0,1),2,(2,3))}
assert not any(all(set(a)|set(b)==set(A)for a,b in combinations(t,2))for t in combinations(all3,3))
# A mod-two kernel word of weight t>0 costs 14t <= 4*C(t,2), impossible for weight at most four (in fact at most seven).
for t in range(1,8):assert 14*t>4*(t*(t-1)//2)
# Per positive-pair slot bounds, including whether its two endpoints are adjacent.
edges=[sum(1<<i for i in t)for t in keys];tri=[i for i in range(16)if i.bit_count()==3]
for s in edges:
 for t in tri:assert sum(1 for f in edges if (f&s).bit_count()==1 and f&t==f)==2
assert len([(s,t)for s,t in combinations(edges,2)if(s&t).bit_count()==1])==12
assert max(sum(a[i]*a[j] for i,j in combinations(range(6),2)if(edges[i]&edges[j]).bit_count()==1)+sum(x*(2-x)for x in a)for a in product(range(3),repeat=6))==48
print('PASS charge/norm; both disjoint inverse types; triangle/three-mother contradiction; weight <= 7 parity obstruction; pair capacity <= 48.')
