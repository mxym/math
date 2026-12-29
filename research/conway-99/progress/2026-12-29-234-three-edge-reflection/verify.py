from math import comb,prod
from itertools import product
# Exact costs for every local five-site case. x never lies in the two marked edges.
for z,t in product((-1,0,1),range(5)):
 cost=21*5+2*5**2-14*(2+t)+34-2*(7*(4+z)+4*5)
 assert cost==65-14*(t+z)
 if t+z>=2:assert cost==37 or cost<33
assert 21*4+2*16-28==88 and 88+34-2*(7*4+4*4)==34
assert 21*6+2*36-42==156 and 156+4*34-4*(7*6+4*6)==28
assert 28+23-2*(7*2+4)==15
tu=[(a,b,28-a-b)for a in range(29)for b in range(29-a) if a+2*b+3*(28-a-b)==54 and b+3*(28-a-b)==27]
assert tu==[(3,24,1)]
P=range(6);blocks=[(2*i,2*i+1)for i in range(3)]
from itertools import combinations
for tr in product(*blocks):
 N=[set(tr),*(set(e)for e in blocks)]
 for e,f in combinations(blocks,2):
  for a,b in product(e,f):
   N.extend([{a,b}]*(2-int(a in tr and b in tr)))
 assert len(N)==25 and min(sum(p in n for n in N)for p in P)==8
 N+= [{p}for p in P if sum(p in n for n in N)==8]
 assert sorted(next(iter(n))for n in N if len(n)==1)==sorted(tr)
 assert all(sum(p in n for n in N)==9 for p in P)
 for i,e in enumerate(blocks):
  Q=set(P)-set(e);n=[s for s in N if not s&Q]
  assert len(n)==2 and set(e)in n and {tr[i]}in n
for e in range(2):
 best=0
 for h3 in range(3):
  for h2 in range(7):
   h1=24+2*e-2*h2-3*h3;h0=25-h1-h2-h3
   if min(h0,h1)>=0 and h2+3*h3<=6-e:best=max(best,8*h0+4*h1+2*h2+h3)
 assert best==116-10*e
 assert min(best, 216 if e==0 else 96)==(116,96)[e]
for a,b,c,l,g in product(range(5),repeat=5):
 n2=3*c+2*l;G=a+b+n2+c+6*g;R=b+2*n2+3*c
 assert 9*(G-6*g)-4*R==9*a+5*b+2*l
print('PASS 15 five-site costs, eight labelled triple pins, [3,24,1] physical height census, 116/96 receiver bounds and 3125 component-ledger tests.')
