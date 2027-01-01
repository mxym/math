from itertools import product
if not __debug__:
    raise RuntimeError('assertions required')
# Any private q=3 neighbour would force product ten. No crossing-eleven
# or crossing-twelve completion then has such a private negative.
assert [j for j in range(-10,11) if abs(j)!=9 and 2*j-4>=10+2+2]==[10]
assert all(max(r)<=2 for r in product(range(1,5),repeat=4) if 16-sum(r) in (11,12))
for L,v in product(range(1,13),(1,2)):
    assert 12+2*L>v*L+6*(3-v)
assert 4+3+2+3>10
# For a synchronized class of n choices in one pool, ceil(n/2) different
# neighbours are required. Each of the other omitted types is a singleton.
live=[]
for miss in product(range(2),repeat=3):
    full=12-sum(miss)
    demand=[(full+1)//2+sum(miss)-x for x in miss]
    if max(demand)<=6:
        live.append(miss)
assert live==[(0,0,0)]
print('PASS synchronization, high adjacency and distinct omission capacities')
