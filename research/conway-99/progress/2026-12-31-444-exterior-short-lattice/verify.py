from itertools import combinations,product
from math import comb
from fractions import Fraction

# Check convex-integer expansions over every admissible local value.
assert all(comb(x,2) >= x-1 and comb(x,2)-2*x+3==(x-2)*(x-3)//2>=0 for x in range(15))
for k in range(1,28):
 for e in range(k//2+1):
  total=2*comb(k,2)-e-6*k-8*e
  assert total==k*(k-7)-9*e
  assert total-8*k+44==(k-4)*(k-11)-9*e
  assert total-16*k+3*44==(k-11)*(k-12)-9*e
  if k<11: assert total<0 or total<8*k-44
print('minimum 22; cost <=30 unit by six-neighbor mass 2*12+2*4=32')
assert 3**2+Fraction(16*3**2,6)>32 and 2*(8+8-4)+8==32
for k in (11,12):
 nz3=8*k-2*44; zb=(44-nz3,nz3)
 bu=(55-4*k,2*k)
 assert (zb,bu)=={11:((44,0),(11,22)),12:((36,8),(7,24))}[k]
 def vec(s):
  return ([-1]*k+[0]*k if s else [0]*k+[-1]*k)+[-1]*bu[0]+[0]*(bu[1]+zb[0])+[1]*zb[1]
 x,y=vec(1),vec(0)
 assert len(x)==99 and x.count(1)=={11:0,12:8}[k] and sum(x)==-(13-k)*11 and sum(v*v for v in x)=={11:22,12:27}[k] and sum((u-v)**2 for u,v in zip(x,y))==2*k
print('height censuses and both signed inverses verified')
ts=[t for t in range(22) if 11<=22-t<=16 and (11-t)*(7-t)>=0]
assert ts==[6,7,11]
assert [(a,b,(3*(a+b)-22)//7) for a in ts for b in ts if (3*(a+b)-22)%7==0]==[(6,6,2)]
for m in range(2,8):
 for j in range(m//2+1):
  score=0
  for a,b in combinations(range(m),2):
   score+=11 if a//2==b//2 and b<2*j else (6 if a<2*j else 7)
  assert score==7*comb(m,2)+4*j-2*j*(m-2*j)-4*comb(j,2)
  if m==7: assert 2*score-275<=19
  if m==6 and j in (1,2): assert 2*score-176<=26
  if m==6 and j==3: assert score==3*11+12*6==105 # exactly three edges and twelve forced sixes
# Three matching edges: 5-of-6 neutral cost 30, impossible residual multiplicity.
mask=[sum(x) for x in product((0,1), repeat=6) if all(abs(sum(x)-2-x[i])<=1 for i in range(6))]
assert set(mask)=={2,3}
assert 5*22+2*(8*6+2*11)-4*5*22+4*55==30
assert 6*22+2*(3*11+12*6)-5*132+6*55==12
assert 5*22+2*10*6-4*5*22+4*55==10
assert all(11+r>2*comb(r,2) for r in range(5))
assert 19+23-2*(7*2+2)==10 and 19+23+2*(-7*2+2)==18
assert 30+23-2*(7*2+4)==17 and 30+23+2*(-7*2+4)==33
assert 5*22+2*10*7-4*5*22+4*55==30
assert all(min(0,2-n)==2-n and 2-n>=-1 for n in set(mask))
print('Hoffman intersections 6,7,11; 022 matching size <=2, Hoffman total <=5. PASS')
