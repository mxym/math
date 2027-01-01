from fractions import Fraction as F
from itertools import product
n=22
def C(n,k):
 from math import comb
 return comb(n,k)
def beta(v,n):
 q,r=divmod(v,n)
 return r*(q+1)**2+(n-r)*q*q
for i,j in product(range(n),repeat=2):
 assert sum((12*(i==k)+2)*(int(k==j)-F(1,28)) for k in range(n))==12*(i==j)
# Independent polynomial expansion, with <1,x>=4(s-r), <1,v>=r, <v,x>=0, ||x||²=X.
for s,r,X in product(range(7,16),range(0,7),range(101)):
 sy=28*s+14*r
 q=88*s*s-8*s*r-64*s*(s-r)+4*r+16*X
 pr=(q-F(sy*sy,28))/12
 size=2*s*s-4*s-X+F(2*s-r,4)
 assert 36*(size-pr)==21*((2*s-r)**2-6*s-r-4*X)
for s,r in ((8,0),(9,0),(12,0),(8,1),(8,2),(8,4)):
 m=4*(s-r);cand=[]
 for t in range(23-r):
  if not(22-r-t):continue
  x=beta(m,22-r-t)
  if x<m:continue
  val=21*((2*s-r)**2-6*s-r-4*x)
  lower=2*s if not r else (56 if r==1 else 0)
  if val>=lower:cand.append(t)
 if not r and s==8:assert not cand
 else:assert max(cand)=={(9,0):1,(12,0):2,(8,1):0,(8,2):2,(8,4):5}[s,r]
assert 2*C(8,2)-8*C(4,2)==8
print('PASS projection and 6363 rational identities')

# Restrict 8 height-pair units to C. Enumerate all possible counts of
# heights 0 through 4 on C by exact sums, not just the convex estimate.
for r in range(3):
 possible=set()
 for a,b,c in product(range(23),range(9),range(3)):
  # a twos, b threes, c fours. Anything higher costs >8.
  ones=4*(8-r)-2*a-3*b-4*c
  blind=22-r-a-b-c-ones
  remaining=8-a-3*b-6*c
  if min(ones,blind,remaining)<0: continue
  if r and remaining<12-10:continue
  if r and remaining==2:
   assert 2< C(3,2) and 16-14==12-10==2
   if r+blind>2:continue
  possible.add(blind)
 assert possible==[set(),set(),{0,1}][r]
print('PASS 016 requires two hits, with at most one blind site at equality')
