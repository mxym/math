from itertools import product
from math import comb
C=(0,8,16,10,18,12,6)
assert all(c%7==j for j,c in enumerate(C))
for b,lower,min_norm in [(1,22,22),(2,42,23),(3,62,28)]:
 assert 23+lower-25*b+2*b*b == min_norm
for c,s in product(C,range(4)):
 e=c+14*s
 for b in range(3):
  if b and e<(0,22,42)[b]:continue
  if e==0:continue
  assert b+(c==0)<=s
for c,u in [(170,27),(184,30),(198,33),(212,35)]:
 print('C, max unpaired excluding s, max container:', c,u+(212-c)//14,u+(212-c)//14+2)
Q={m for m in range(3,24)for q in range(36)for ell in (0,1) if (lambda b:m*(29*b-198*ell)**2<=49*b*(99-m)*(99-b))(99-q-m)}
assert Q<= {3,4}
for m in (3,4):
 for e in (0,1):
  bound=m*(14-e)-(2-e)*comb(m,2)-m//2
  assert bound>=(35 if m==3 else 42)
assert max(sum(ts)for ts in product(range(7),repeat=3)if sum(comb(v,2)for v in ts)<=9)==9
assert max(m for m in range(100)if 6*(2*m-12)<=212)==23
print('PASS E212 nonmutual/extra-site bounds; finite mixing/s-site subdomains')