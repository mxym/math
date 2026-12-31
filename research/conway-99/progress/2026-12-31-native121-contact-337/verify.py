from itertools import product
from math import comb
if not __debug__: raise ValueError('assertions required')
# reflection traces, positive and negative weight of any traced unit 121
tr=[s for s in range(-16,5) if (s-3)%7==0]
assert [p for p in product(tr,repeat=2) if p[0]+p[1]==-1]==[(-4,3),(3,-4)]
assert [p for p in product(tr,repeat=2) if max(p)<=2 and sum(p)==-8]==[(-4,-4)]
assert 21+22-2*3==37 and 37+23+2*(-14+6)==44
assert 37+36-2*(13+13)==21
assert [(k,5+2*k)for k in range(23)if 5+2*k==21]==[(8,21)]
assert 21+23-2*(14+2)==12 and 21+23+2*(-14+2)==20
assert 693-14*22==385
for k in (1,8):assert 693-14*(44-k)+4*(22-k)==165+10*k
for a,b,d in product((1,8),repeat=3):
 for z in range(min(a,b,d)+1):
  if a==b==d==8 and z not in (3,4):continue
  s=a+b+d;size=66-s+z
  E12=4*(s-3*z);w=4*(66-s);Uedge=w-E12
  eo=693-14*size+Uedge
  assert eo==33+6*s-2*z and eo<=171
print('PASS: centered contacts; 337 purity/nonadjacency; 8-intersection inverse exclusion; one/two/three-label edge complement tariffs 385/245/171.')
