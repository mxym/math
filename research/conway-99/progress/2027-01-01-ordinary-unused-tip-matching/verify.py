from itertools import product
from math import comb
# Exact three-tip endpoint; L,a,b constraints derive from the physical station.
pop=[(L,A,B,C,D)for L,A,B,C,D in product(range(13),range(3),range(3),range(2),range(2))if A+D<=2 and B+C<=2 and L+A+D<=11 and L+B+C<=11]
Z=lambda p:sum(p)
I=lambda p:2*Z(p)+sum(p[3:])
assert max(map(Z,pop))==13 and max(map(I,pop))==28
assert all(L==9 and A+D==B+C==2 for L,A,B,C,D in pop if L+A+B+C+D==13)
assert comb(11,2)-5-32-18==0
# Check every integral triple E_MM,E_MU,E_UU consistent with pair/degree capacities.
cases=0
for d in range(15):
 for w in range(d//2+1):
  u=d-2*w;v=comb(d,2)-w
  h=min(6*d,2*v+12*w,12*w+2*w*u+2*comb(u,2))
  for x in range(12*w+1):
   for y in range(min(24*w-2*x,4*w*u,12*u)+1):
    z=min(2*comb(u,2),(12*u-y)//2)
    # E_MM can contain at most w physical mate edges (multiplicity 12).
    xcap=12*w+2*(comb(2*w,2)-w)
    assert x<=xcap
    assert min(x+y+z,2*v+12*w)<=h
    cases+=1
print('PASS: all',cases,'matching majorants;',len(pop),'three-tip populations; maximum z/I 13/28')
