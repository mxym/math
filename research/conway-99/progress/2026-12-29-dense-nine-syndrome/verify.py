from itertools import combinations,product,permutations
from math import comb
from collections import Counter
M=(7,11,13)
def norm(M):
 return min(tuple(sorted(sum((r>>p[j]&1)<<j for j in range(4))for r in M)) for p in permutations(range(4)))
assert {norm(m) for m in product(range(16),repeat=3) if sum(k.bit_count() for k in m)==9 and all((a&b).bit_count()<=2 for a,b in combinations(m,2)) and all(sum((x>>a&1)*(x>>b&1) for x in m)<=2 for a,b in combinations(range(4),2))}=={norm(M)}
cols=tuple(sum(((r>>j)&1)<<i for i,r in enumerate(M)) for j in range(4))
assert sorted(x.bit_count() for x in cols)==[2,2,2,3]
assert all((r&s).bit_count()==2 for r,s in combinations(M,2))
res=[2-(r&s).bit_count() for r,s in combinations(cols,2)]
assert sorted(res)==[0,0,0,1,1,1]
assert (210+14*3)+9*22-6*70==30 and (210+14*4)+9*22-6*70==44
assert [c for c in range(-7,8) if 11+2*c in (-3,-5)]==[-7]
assert all(14*s>2*s*(s-1) for s in range(1,8))
assert not any(all((x+y)%3==0 for x,y in combinations(a,2)) for a in product([1,2],repeat=3))
assert [(m,max(0,6*m-132)) for m in (25,26)]==[(25,18),(26,24)]
print('PASS nine-edge orbit; six distinct matched singles; three residual pair slots; norms 30/44; same T lift; ternary eight-site bound; 18/24 demands.')
