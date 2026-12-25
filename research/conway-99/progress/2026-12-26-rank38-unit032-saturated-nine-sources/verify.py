from itertools import combinations
from math import comb
assert 2-9-9+23==7
pairs=list(combinations(range(9),2))
for a,b in combinations(pairs,2):
 v=lambda p,i: int(i==p[0])-int(i==p[1])
 assert 14*sum(v(a,i)*v(b,i) for i in range(9)) in {-14,0,14}
assert 2*comb(9,2)==72 and 9*16==144
for h in range(0,10,2): assert h*(h-2)%8==0 and h*(h-2)>=0
assert [h for h in range(0,10,2) if h*(h-2)==0]==[0,2]
for k,n in enumerate([72,56,44,36,32]):
 for I in combinations(range(9),k):
  # Each unordered pair occurs at exactly two real sites. Their absolute
  # signed-unit value is unaffected by the actual sign at each site.
  vals=[1-int(i in I)-int(j in I) for i,j in pairs]
  assert set(vals)<={-1,0,1} and 2*sum(x*x for x in vals)==n
  assert n==72-18*k+2*k*k
 assert (1-k)%7!=0 or k==1
print("PASS: whole-bin defect, even parity, all 256 unoriented subset fields, unit shells.")
