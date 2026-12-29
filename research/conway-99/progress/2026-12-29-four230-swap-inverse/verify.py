from math import comb
from itertools import product
# invert one orthogonal parity rectangle over integer formal coordinates
qs=((-1,-1),(-1,1),(1,-1),(1,1))
for a,b in product(qs,repeat=2):
 if a==b or sum(x*y for x,y in zip(a,b))!=0: continue
 axes=[tuple(abs((x+sg*y)//2) for x,y in zip(a,b)) for sg in [-1,1]]
 assert sorted(axes)==[(0,1),(1,0)]
assert not any(14*m<=2*m*(m-1) for m in range(1,8))
for m in range(9):
 assert all(not(14*m<=2*m*(m-1)-2*w) for w in range(1,29) if m<=8)
for k,e in product((3,4),range(9)):
 b=67-14*k
 bp=160-32*k+2*(k-2)*e; yp=16*k-2*k*e
 assert bp+yp+16*k==160-4*e
 lower=24*k+2*bp-3*b+yp-10*k
 assert lower==(151 if k==4 else 143-2*e)
 assert (lower<=144-9*e)==(k==3 and e==0)
for h in range(15):
 assert comb(h,2)-(2*h-3)==(h-2)*(h-3)//2>=0
 assert comb(h,2)-(h-1)==(h-1)*(h-2)//2>=0
print('PASS rectangle, binary 8, 18 private/residual height ledgers; cap 3, three-key shores independent')
