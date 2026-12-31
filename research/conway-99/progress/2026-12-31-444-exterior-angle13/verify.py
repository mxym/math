from fractions import Fraction as Q
from itertools import product
from math import comb
assert (24+24-22)//2==13
assert [a for a in range(1,6) if 3*(11-a)<=4*a]==[5]
D=[ds for ds in product((3,4),repeat=6) if sum(comb(v,2) for v in ds)<=2*comb(5,2)]
assert D==[(3,)*6]
assert [k for k in range(6) if 4*k+3*(5-k)==18]==[3]
assert 4*2==2*4 and 3*3>8
for d in [8,7]:
 a0=Q(10-d,4*d*(d+2));a2=Q((d-1)*(20-d),4*d*(d+4));a4=Q((d-1)*(d+1),(d+2)*(d+4))
 assert min(a0,a2,a4)>0
 for t in map(Q,range(5)):
  P2=(d*t*t-1)/(d-1)
  P4=((d+2)*(d+4)*t**4-6*(d+2)*t*t+3)/(d*d-1)
  assert t**4-t*t/4==a0+a2*P2+a4*P4
 n=Q(3,4)/a0;ell=Q(d+2,72)
 assert 3*ell**2/(d*(d+2))==ell/(24*d) and d/ell>55
 print('d',d,'quartic limit',n,'equality requires',d/ell,'sites ->',int(n-1),'lines')
print('angle 13 excluded by 9>8. PASS')
