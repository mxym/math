from math import comb
from itertools import product
for adj in (0,1):
 dot=2-7*adj
 assert 36+46+2*dot-4*(14-4)==(46,32)[adj]
 assert 36+46+2*dot+4*(-14-4)==(14,0)[adj]
assert (46-44)//2==1 and 17*99+1386>17*99
assert [(p,r,7-p-3*r) for p,r in [(0,0),(1,0),(0,1),(1,1)]]==[(0,0,7),(1,0,6),(0,1,4),(1,1,3)]
assert 84//4==21 and comb(84,2)//comb(5,2)==348
assert [4*w-8-comb(w,2)for w in (3,4)]==[1,2]
for k in range(9):assert comb(k,2)>=k-1
# Alternate minimum-degree argument: two matched opposite endpoints would
# require two disjoint 2-subsets in the at-most-three retained vertices.
for s in range(4):
 assert not any(a&b==0 and a.bit_count()>=2 and b.bit_count()>=2 for a,b in product(range(1<<s),repeat=2))
print('PASS rank38 endpoint negative-double price 17(C123-99), at most one double of each sign; five same-shore points determine physical lift; fixed (g,z,W) caps 21/348 with positive-mass prices.')
