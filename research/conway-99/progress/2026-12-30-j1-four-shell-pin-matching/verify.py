from math import comb
angles=(-7,-4,-3,-2,-1,0,1,2,3,4,7)
from itertools import product
assert max(sum(z)for z in product(angles,repeat=4)if all(w!=7 for w in z[1:]))==19
for j,k in ((3,3),(4,4),(7,5)):
 assert 15+2*j>19 and (4+j)//2==k
q,r=divmod(2364,231)
assert (q,r)==(10,54)and 231*comb(q,2)+r*q==10935
assert 2*1182>10*comb(22,2)
print('all three disjoint-key capacities 3/4/5; mixed incidence 2364 -> 10935 checks PASS')
