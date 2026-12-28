"""Integer cases in the 127 common-positive collision and its 026 boundary."""
from itertools import combinations_with_replacement
from math import comb
from fractions import Fraction
def c(n): return n*(n-1)//2
allowed={}
for e in range(4):
 vals=[]
 for k in range(1,20):
  for wp in range(9):
   if k<8 or (k-10)**2<4 or 4*k+14*e+2*wp>52:continue
   if k not in vals:vals.append(k)
 assert vals==[[8,12,13],[8],[],[]][e]
 allowed[e]=vals
assert c(17)==136 and 56-19-4*5==17
for d in range(7):
 assert d<=1+c(d)
 assert c(2+d)<=3+3*c(d)
 assert (c(2+d)==3+3*c(d)) == (d in (1,2))
for t in range(15):
 assert c(t-1)-(t-2)==c(t-2) and c(t-1)-(1-t)==c(t)
# k=13: independent derivation of minimum cost and all cost-2 height patterns.
z=[(sum(c(t-2) for t in P),P) for P in combinations_with_replacement(range(8),8) if sum(P)==26]
assert min(a for a,p in z)==2
assert [p for a,p in z if a==2]==[(3,3,3,3,3,3,4,4)]
assert all(0 not in p for a,p in z if a<=5)
# At k=8,12 there is no residual slack at all.
for k,np in ((8,[2]*8),(12,[3]*8)):
 assert (k-10)**2-4==0 and sum(np)==2*k
assert 3*19-3*7==36 and 8*7-20==36
print('PASS shore-edge cases',allowed,'; extremal charge-zero inverse heights 8/12/13; all 026 eight-site signatures and 0/1/2-replacement gaps')
