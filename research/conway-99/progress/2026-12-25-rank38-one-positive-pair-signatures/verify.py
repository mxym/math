from itertools import product,combinations_with_replacement,combinations
from math import comb
q=7; squares={1,2,4}
assert 3 not in squares and -1%7 not in squares and -4%7 not in squares
assert 3*(-4)%7 in squares
def dot(u,v):return sum(x*y for x,y in zip(u,v))%7
V=list(product(range(7),repeat=2))
assert [x for x in V if not dot(x,x)]==[(0,0)]
Y=[x for x in V if dot(x,x)==4]
assert len(Y)==8 and all(dot(a,b)not in(2,4)for a,b in combinations(Y,2))
for p in product((-1,1),repeat=3):
 n=(3-sum(p)**2)*4%7
 assert n==(4 if len(set(p))==1 else 1)
assert (4*4-2*2)%7==5 and 5 not in squares
assert 9*50-12*comb(9,2)==18<50
groups=[w for w in combinations_with_replacement(range(1,9),4)if all(a+b<=8 for a,b in combinations(w,2))]
assert [w for w in groups if sum(w)==16]==[(4,4,4,4)]
assert [w for w in groups if sum(w)==15]==[(3,4,4,4)]
assert all(k<=2+comb(k,3)for k in range(9))
print('PASS: single midpoint, eight residual vectors with no two compatible, all-group and global charge arithmetic.')
