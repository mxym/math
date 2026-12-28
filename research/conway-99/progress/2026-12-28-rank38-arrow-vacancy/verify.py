from itertools import combinations
from collections import Counter
R=[53,77,83,106,154,166,169,212]
M=[v<<8 for v in R]+[sum((1<<i) for i,a in enumerate(R)if a>>j&1) for j in range(8)]
for shore in (range(8),range(8,16)):
    v=[tuple(sorted((a,b))) for a,b in combinations(shore,2) if (M[a]&M[b]).bit_count()==1]
    assert len(v)==8 and all(sum(i in p for p in v)==2 for i in shore)
    assert not any(all(tuple(sorted(pair)) in v for pair in combinations(S,2))for S in combinations(shore,3))
assert (16*141-2178+3)//4==20 and (16*140-2178+3)//4==16
print('PASS exact 016 deficient-pair graph, dual incoming arrows per high zero, and Z0 >= 20 at D=141.')

