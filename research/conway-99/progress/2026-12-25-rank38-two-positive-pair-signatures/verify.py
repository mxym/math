from itertools import product
from collections import Counter
sq={x*x%7 for x in range(1,7)}
assert 5 not in sq and -4%7 not in sq and 6*2%7 not in sq
W=list(product((1,-1),repeat=3))
def mod(x):return x%7
for v in W:assert (4*(3-sum(v)**2))%7==(4 if len(set(v))==1 else 1)
assert (4-4)%7==0 and ((-6)%7,6%7)==(1,6)
N=9
assert N*(56-6*N)<50
M=[x for x in product(range(9),repeat=4)if list(x)==sorted(x)and max(x[i]+x[j]for i in range(4)for j in range(i))<=8]
assert [x for x in M if sum(x)==16]==[(4,4,4,4)] and [x for x in M if sum(x)==15]==[(3,4,4,4)]
assert 4*(50+3*(-6))//4==32 and 6*4*4//4==24 and 2*(32-24)==16
print('PASS: four-dimensional residue complement, balanced and tetrahedral signs, two-class and total ceilings.')
