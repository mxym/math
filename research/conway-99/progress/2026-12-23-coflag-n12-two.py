#!/usr/bin/env python3
from itertools import combinations
from collections import Counter
M=(53,77,83,106,154,166,169,212)
MT=tuple(sum(((M[i]>>j)&1)<<i for i in range(8)) for j in range(8))
for side in (M,MT):
    pair=Counter((x&y).bit_count() for x,y in combinations(side,2))
    tri=Counter((x|y|z).bit_count() for x,y,z in combinations(side,3))
    assert pair=={1:8,2:20} and tri=={7:32,8:24}
    print(sorted(pair.items()),sorted(tri.items()))
print('PASS: any three C8 rows reach at least seven sites')
