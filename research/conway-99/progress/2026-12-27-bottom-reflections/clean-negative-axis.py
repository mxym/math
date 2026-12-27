"""Short-pair expensive-bin obstruction for genuine 125s. Standard library."""
from itertools import product
import math
# True 016 difference transfer, t private positives on either shore.
# Enumerate the physical integer populations as in the 016-021-translated relation.
high=[(d0,c2,c0,d2) for d0,c2 in product(range(2),repeat=2) if d0+c2>0 for c0 in range(8,12) for d2 in range(9) if c0+d2==7+d0+c2]
# An H negative cannot avoid 8 negative clean W sites, since its >=4 W neighbours cannot lie among three spare.
post=[v for v in high if v[1]==0]
assert post==[(1,0,8,0)]
# Degrees into W,H for a W point and any W neighbor.
for d in range(12):
    if 8-(2+d)+1<=5:
        assert d>=2
for dw in range(1,12):
    assert 2+dw-1>=2
# 2x2 cross graph private-pair saturations
cts={}
for z in range(16):
    rows=[sum((z>>(2*i+j))&1 for j in range(2)) for i in range(2)]
    cols=[sum((z>>(2*i+j))&1 for i in range(2)) for j in range(2)]
    o=(rows+cols).count(2)
    cts[o]=cts.get(o,0)+1
assert cts=={0:7,1:4,2:4,4:1}
# At d<=32 and 4 crossed points: D_P - difference has charge 2, norm d-6;
# both P entries +1 => square >=26. True 226 at the minimum.
for d in range(30,33,2):
    assert (d-6>=26)==(d==32)
print('PASS:',len(high),'eight-root 016 populations before H-row, sole after:',post)
print('PASS:',cts,'cross graphs; d=32 forced and ruled out at eight receipts')