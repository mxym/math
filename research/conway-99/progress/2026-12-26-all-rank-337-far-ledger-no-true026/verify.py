from itertools import combinations,product
from math import comb
assert 35+23+2*(-3*7+2)==20
assert 35+36+2*(-4*7+4)==23
assert 35+50+2*(-4*7+4)==37
assert 36+34-2*(14+8)==26
assert 26+23-28==21 and 26+23-42==7
for s,e,goal in ((3,3,20),(4,4,23),(4,3,37),(5,4,44),(5,5,30)):
 assert 2*s*s+3*s+35-14*e==goal
for n1,n2,n3,n4 in product(range(6),repeat=4):
 E=n2+2*n3+3*n4; W=n3+2*n4
 assert n4==2*W-E+n2
for k in range(0,3):
 for fval in range(-2,3):
  if k==1: assert (-k-fval==1)==(fval==-2)
  if k==2: assert -k-fval!=1
for c,t in enumerate((6,7,8,8,8)):
 assert t==min(8,6+c)
assert all(len(set(a)&set(b))>=2 for a in combinations(range(4),3) for b in combinations(range(4),3))
print("PASS: full no-true-026 raw-135 far ledger; both nonnegative corrections and both pure prices.")
