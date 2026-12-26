from collections import Counter
from itertools import combinations
R = [53,77,83,106,154,166,169,212]
C = [sum(((r >> k) & 1) << j for j,r in enumerate(R)) for k in range(8)]
for side in (R,C):
    assert Counter((a & b).bit_count() for a,b in combinations(side,2)) == {1:8, 2:20}
    walk = Counter()
    for p,nb in enumerate(side):
        for q in range(8):
            if nb>>q&1: continue
            opp=sum(1<<j for j,r in enumerate(side) if r>>q&1)
            deg = [sum(1 for j,r in enumerate(side) if (opp>>j&1) and (r>>i&1)) for i in range(8) if nb>>i&1]
            assert len(deg)==4 and set(deg)<= {1,2}
            walk[sum(deg)]+=1
    assert walk=={6:16,7:16}
print('PASS: both orientations; 16+16 walks; 8+20 same-shore codegrees')