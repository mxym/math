from itertools import product
from fractions import Fraction as F
# Original negative-pair incidence: endpoint-isolate twice, isolate pairs once.
P=range(5)
N=[(a,b) for a in P for b in P if a<b for _ in range(2 if a<2<=b else 1)]
assert len(N)==16
for j in (0,1):
 for delta in ((4,) if not j else (-3,4)):
  ok=[]
  for nIso in range(4):
   pos=set(range(2,2+nIso))|({0} if j else set())
   b=len(pos);n=b+delta
   forbidden=sum(any(x in pos for x in pair) for pair in N)
   if 0<=n<=16-forbidden:ok.append((b,n))
  assert ok==({(0,4):[(0,4),(1,5)],(1,-3):[(3,0)],(1,4):[(1,5)]}[j,delta])
for q,a in product(range(-5,6),repeat=2):
 s=3*q-7*a
 assert 2*s*s-12*q*s+77*a*a-66*q*a+22*a*s==-18*q*q+21*a*a
assert [9*21-21*(4+2*b)-18+21 for b in (0,1)]==[108,66]
for n,cap in [(18,3),(24,4)]:
 assert max(r for r in range(n//2+1) if (z:=9*n-42*r)==0 or z>=14)==cap
print('PASS native Hoffman positive/negative contact census and integral 77-site projection')