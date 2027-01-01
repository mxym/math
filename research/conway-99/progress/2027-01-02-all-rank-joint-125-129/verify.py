"""Zhang, Yongxian. Integer checks on the rank-free two-inventory argument."""
from itertools import product
if not __debug__:raise RuntimeError('enable assertions')
states=set()
for a,b,c,d in product(range(2),repeat=4):
    if a+b-c-d==1:states.add((a+b,c+d))
assert states=={(1,0),(2,1)}
for e in (-1,1):
    size=23+32+2*e-4*7
    h=16+e-7
    assert size==27+2*e and h==9+e
    rows=sorted([h,h-7])
    assert 16+e not in rows
    if e==1:assert h>8
U=(-4,-2,-1,0,1,2,4)
def fit(M):
    a,b,c,d=M
    return sorted((a+b,c+d))==[1,8] and sorted((a+c,b+d))==[1,8]
assert not any(fit(M) for M in product(U,repeat=4))
mixed=[M for M in product(range(-4,5),repeat=4) if fit(M)]
assert len(mixed)==4 and all(sorted(M)==[-3,4,4,4] for M in mixed)
assert sorted((x,y)for x,y in product(range(-4,5),repeat=2) if x+y==7)==[(3,4),(4,3)]
assert 8<9<15 and 8<10<17 and 8<14
assert 7-14-1-1==-9
print('PASS: two acute types, no ordinary cross-table, four mixed tables, all with three fours.')
