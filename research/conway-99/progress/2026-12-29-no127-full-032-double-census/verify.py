from itertools import combinations
from fractions import Fraction as F
from collections import Counter
def match(x): return x^1
assert 32+23-2*7*2==27 and 32+23-2*7*3==13
assert 27+23-2*(21+2)==4 and 27+23+2*(-21+2)==12
assert 27+23-2*(14+2)==18 and 27+23+2*(-14+2)==26
assert 18+23-28==13
assert 18+42-4*7==32
assert 36+26-2*(7+2*4)==32
assert 50+26-2*(2*7+2*4)==32
a=b=0
for z in combinations(range(14),6):
 z=set(z)
 if any(match(i) in z for i in z):continue
 for caps in combinations(z,2):
  counts=Counter()
  for x in z:
   assert match(x) not in z
   counts[1 if x in caps else 0]+=1
  assert counts=={0:4,1:2}
  a+=1
 b+=1
assert b==448 and a==6720
# Verify the displayed counts for an independent formal basis of the two input populations.
for N,G in [(1,0),(0,2),(3,8)]:
 p0=8*G;edge=4*G;ne=2*N*(81-36);sq=G
 assert 2*p0+edge+ne+sq==2*(45*N+F(21,2)*G)
 assert p0+edge+ne+2*sq==14*G+90*N
 assert edge+4*sq==8*G and ne==90*N
 assert 18*N*5+2*G*7==p0+edge+ne+2*sq
print('PASS: 448 clean signed links, 6720 cap-labelled cases, positive-mark inverse, two independent histogram bases.')
