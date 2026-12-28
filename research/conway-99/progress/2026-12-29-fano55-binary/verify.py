from itertools import combinations,product
from math import comb
assert __debug__
for k,u,v,w in [(1,3,3,10),(2,2,2,8),(4,0,0,4),(4,2,5,13)]:assert k+2*u+v==w
assert 2*(29-13)==32
assert 12*32-160+2*32**2-25*32==1472
assert 32*9//2-2*67==10 and 1472//4-4*(32*9//2)+4*67==60
zs=[v for v in range(68)if 6*v<=60-10];assert max(zs)==8
sets=[sum(1<<i for i in v)for v in combinations(range(8),5)]
assert any((a&b).bit_count()==2 for a,b in combinations(sets,2))
assert all(max((a&b).bit_count(),(a&c).bit_count(),(b&c).bit_count())>=3 for a,b,c in combinations(sets,3))
assert (4-1)//2==1
for d,expected in [(4,[]),(5,[(1,2,2)]),(6,[(2,2,2)])]:
 c=(d-1)//2
 vs=list(combinations(range(1,2**c),2))
 assert sorted(set(tuple(sorted(x))for x in product(range(3),repeat=2**c-1)if sum(x)==d))==expected
assert (32+32-32)//2==16
print('PASS 4 Fano intersection types, 32-site 5-regular moment, 56 blind choices /',comb(56,3),'triplets; d=4 impossible')
