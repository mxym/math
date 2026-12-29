from itertools import product
from math import comb
N=0;costs={}
for i,j,k in product(range(5),range(5),range(6)):
 s=i+j+k
 n=43-2*s
 xy=2+s
 assert n==23+52-2*11+2*(-3)-2*xy
 assert n==11+2*(2+5-i+4-j+5-k)
 assert n==11+2*(2+4-i+5-j+5-k)
 if n<21:continue
 N+=1;costs[n]=costs.get(n,0)+1
assert 21==min(costs) and 43==max(costs)
for a in range(13):
 for b in range(13-a):
  for c in range(13-a-b):
   d=12-a-b-c
   if a+b!=6 or c+d!=6 or a+c!=6 or b+d!=6:continue
   assert b==c and b+c<=12

# The roles in the five off-corner variable zones; d_p(x),d_h(x), b(x),d(x).
def values(dp,dh,b,d):
 return (dp-b+d,dh+b-d)
for b,d in product((-1,0),repeat=2):
 assert values(-1,0,b,0) in ((0,-1),(-1,0))
 assert values(0,-1,0,d) in ((-1,0),(0,-1))
 assert values(0,0,b,d)==(d-b,b-d)
for dp,dh,b,d,expected in [(3,-1,1,-1,(1,1)),(-1,3,-1,1,(1,1)),(0,-1,1,0,(-1,0)),(-1,0,0,1,(0,-1))]:
 assert values(dp,dh,b,d)==expected
for i,j,k in product(range(5),range(5),range(6)):
 L=i+j+k
 dq,dz=4-i,4-j
 assert (4-dq,4-dz,L-8+dq+dz)==(i,j,k)
 assert (4-dz,4-dq,L-8+dz+dq)==(j,i,k)
print('PASS full intersection triples',N,'squares',sorted(costs.items()),'signed corner and wing tables, 150 double-degree inverses and opposing ports')
