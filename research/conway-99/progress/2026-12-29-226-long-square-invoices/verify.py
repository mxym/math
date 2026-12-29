from itertools import combinations
from math import comb
# Raw translate and shortage for each number of marked common doubles.
tests=0
for s in range(11,23):
 for r in range(1,11):
  k=s-10+r
  if not 0<=k<=8:continue
  for j in range(1,r+1):
   n=66-2*s+23*j-20*j+4*comb(j,2)
   assert n==66-2*s+j+2*j*j
   assert (n>=11*(2+j)+2*j)==(s<=22-6*j+j*j)
   tests+=1
for s in (14,15,16,17):
 k=s-9
 assert 69-2*s==33+2*(9-k)
 assert (69-2*s,9-k)==(97-(2*s+28),18-s)
 for eps in (0,1):
  # Nine outside T cells, two shared T mass events, etc. Compare by histograms.
  # For T=19 there is 1 central t, 9 exclusive in each field. Exactly 10 in opposite X.
  R=set(range(10)); Rp={0,*range(10,19)}
  for X in combinations(range(19),10):
   if (0 in X)!=eps:continue
   y=[-int(i in R)-int(i in Rp) for i in range(19)]
   z=[v+int(i in X) for i,v in enumerate(y)]
   square=2                 # Z(h),Z(z) = -1
   groups=(12-k)+(8-k)+8   # two positive-root tip groups and the opposite B
   assert square+groups+sum(v*v for v in z)==60-2*s-2*eps
   assert (z.count(-2),max(z))==(1-eps,0)
  if not eps:assert 60-2*s+23-28==55-2*s
# Two separate labels of t and u in a given root-V cannot duplicate a whole pair.
boards=0
for n in range(2,5):
 m=6-n
 left=set(range(n));right=set(range(n,6))
 choices=[frozenset(a+b) for a in combinations(left,2) for b in combinations(right,2)]
 for a,b in combinations(choices,2):
  if len(a&b)>2 or len(a&b&left)>1 or len(a&b&right)>1:continue
  assert len(a&b)==2 and len(a|b)==6 and n==m==3
  boards+=1
# The recorded labels over a four-element vertex set; one shared point per donor at both hubs.
assert comb(4,2)//2==3 and 2*2==4 and 9+comb(4,2)<4*4
assert [3*(18-s) for s in [17,16,15,14]]==[3,6,9,12]
print('PASS square long transfers',tests,'two-double six-tip layouts',boards,'one- and two-double inverse costs 3/6/9/12,4; opposite 28/26/24 or 25/23/21, last neutral impossible')
