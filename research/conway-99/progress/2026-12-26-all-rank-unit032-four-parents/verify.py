from itertools import combinations
from math import comb
M=(53,77,83,106,154,166,169,212)
C={0,1,2,7}; B={1,3,5,7}
for pos,neg in ((C,B),(set(range(8))-C,set(range(8))-B)):
 for rr in range(8):
  assert sum((M[rr]>>j)&1 for j in neg)==(1 if rr in pos else 3)
 for j in range(8):
  assert sum((M[i]>>j)&1 for i in pos)==(1 if j in neg else 3)
 for i,k in combinations(pos,2):
  assert {j for j in range(8) if (M[i]>>j)&(M[k]>>j)&1}.isdisjoint(neg)
  assert (M[i]&M[k]).bit_count()==2
for m in range(6,100):
 assert 2*comb(m,2)>4*m
assert 2*comb(5,2)==4*5 and 5%2
for p,A,B,C in [(3,3,64,20),(4,35,96,13)]:
 q=10-p;lim=224*(16-(p-1)*(q-1))
 for h in range(10):
  d=min((q+3)*h%16,-(q+3)*h%16)
  assert A*d*d>=B*h-C*h*h
 assert A*lim<B*142-C*288
 maxH=2*((A*lim+C*288)//(2*B))
 assert (144-maxH)//2==(6 if p==3 else 12)
assert comb(9,2)*4+9*16==288
print('PASS: exact parent deck; absolute degree four; two nine-edge remainder prices; seven-face component cap eight.')
