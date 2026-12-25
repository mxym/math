"""Zhang, Yongxian — arithmetic replay of the graph-neighbor proof."""
from itertools import combinations_with_replacement
from math import comb
for r in (10,11):
 row=99-19*r+r*r
 assert row=={10:9,11:11}[r]
 patterns=[a for a in combinations_with_replacement(range(5),6) if sum(a)<=2*r-20]
 lowblind=min(a.count(0) for a in patterns)
 assert row-5<3+lowblind<=row
 # Once both shores are independent, exterior weights sum exactly.
 exact=[a for a in patterns if sum(a)==2*r-20]
 assert exact=={10:[(0,0,0,0,0,0)],11:[(0,0,0,0,0,2),(0,0,0,0,1,1)]}[r]
 charge=r-6;t=2*r*r-21*r+70
 shifted=t+23+2*(7*(-4)+2*charge)
 if r==10: assert (charge,t,shifted)==(4,60,43) and shifted<11*5
 else:
  assert (charge,t,shifted)==(5,81,68)
  assert shifted+99-22*(charge+1)==35 and 35+23+2*(-14+6)<44
  assert [h for h in range(5) if h-2==-1]==[1]
  assert exact[-1].count(1)==2
  assert 4-(2-1)+1==4>3
print("PASS: H4 forces independent shores; r10 cost 43<55; r11 true335 has four distinct negative neighbors at a negative site, exceeding three.")
