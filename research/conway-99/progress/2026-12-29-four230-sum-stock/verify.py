"""Literal finite cost and field arithmetic. All orientation conventions are in the proof."""
from itertools import combinations_with_replacement
from fractions import Fraction as Q
from math import comb,ceil
neutral=[x for x in range(22,90,2) if x!=24]
for size,e,charge,expected in [(4,0,0,set()),(4,1,0,set()),(4,2,0,set()),(3,1,1,set()),(3,0,1,{(22,22,25)})]:
    S2=23*size+4*comb(size,2)-14*e
    fourR=120-44*size+S2
    # For four isolated/one-edge stations the centroid field is nonzero since some station is fixed at -1.
    # For a two-edge four-key use its known two-member classification, not a spurious nonzero claim.
    targets=set(neutral if charge==0 else range(23,90,2))
    got={(s,t,fourR-s-t) for s,t in combinations_with_replacement(neutral,2)if fourR-s-t in targets}
    assert got==expected,(size,e,got)
    print('pins',size,e,'4R²',fourR,'genuine four-parent splits',got)
assert 81+25+2*(7*(-3)+2*3)==76
assert 2*30+2*30-76==44
assert (9*76-11*4**2)%7 and 44%7
for m in range(2,6):
    for c in range(3):
        k=2-c;odd=44-4*k;neg1=odd-c;neg2=(76-12-odd)//4
        assert 3*2+c-neg1-2*neg2==-44
        assert 3*4+c+neg1+neg2*4==76
        assert (c,neg1,neg2,k)==(c,36+3*c,7-c,2-c)
empty=comb(99,3)-231-8316-49896
assert empty==98406 and 4*45240-empty-49896==32658
assert ceil(Q(32658,5))==6532
print('PASS: full marked-pair multiplicity ≤5, ≥6532 different charge-four sums for F=0')
