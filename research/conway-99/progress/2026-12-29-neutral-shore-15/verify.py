"""Verify the finite cases and moment arithmetic; all inputs are SRG(99,14,1,2) constants."""
from math import comb
assert __debug__
def cap(s,m,q):return s*s-(22-2*q)*s+99+2*m-(m+11*q)
for h in range(15):
 assert (h==0)+(comb(h-1,2)if h>=3 else 0)==1-h+comb(h,2)
 assert h<=2+(comb(h-1,2)if h>=3 else 0)
remain=[]
for m in range(1,16):
 for s in range(7,m+1):
  if s<=8:
   assert m*(s-6)<4*s;continue
  if cap(s,m,0)<0:continue
  for e in range(comb(m,2)+1):
   q=m*(m-1)-14*s-18*e
   if q>=0:remain.append((m,s,e,q))
assert remain==[(15,14,0,14),(15,15,0,0)]
assert 7*14==98<56+54
for r in (-1,0,1):
 for k in range(-10,11):
  x=r+3*k;assert x*x-r*r>=x-r
assert 3*15%3==0 and 5%3!=0
for s in range(7,35):
 assert cap(s,6,2)==(s-9)**2+2
 assert cap(s,2,3)==(s-8)**2+4
assert 2*84912==169824
print('PASS all m<=15, only two spectral endpoints; 98<110 and 3 does not divide 5')
