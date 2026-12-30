from itertools import product
from math import comb
assert [s for s in (-7,-4,-3,-2,-1,0,1,2,3,4,7) if s-11 in (-7,-4,-3,-2,-1,0,1,2,3,4,7)]==[4,7]
for t in product((4,7),repeat=6):
    b=t.count(4)
    w2=4*18+2*sum(t)+4*22-4*4*11
    assert w2==68-6*b
    d2=4*21+2*4**2
    y2=w2+d2+2*(-2*4*7)
    assert y2==72-6*b and (y2>=44+2*12)==(b==0)
assert (18%7,11%7,22%7,(6*4)%7)==(4,4,1,3)
s0=(22-5*4)%7
assert s0==2
# Coordinates of h are (t1,...,t5,k) in the orthogonal basis f1...f5,δ−Σfi.
for h in product(range(7),repeat=6):
    z=[4*a%7 for a in h[:5]]
    hdelta=(sum(z)+s0*h[5])%7
    n=(4*sum(a*a for a in h[:5])+s0*h[5]**2)%7
    assert (4*n-sum(u*u for u in z)-2*(hdelta-sum(z))**2)%7==0
print('PASS: all 64 four-mark charged masses, six excluded, five-mark basis all 117649 coordinates.')
