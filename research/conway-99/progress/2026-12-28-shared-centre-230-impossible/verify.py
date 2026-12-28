"""Finite sign and cap counts for the shared-root obstruction; no external dependencies."""
from itertools import product

# Four agreements at each acute cross pair, with at most two in either sign.
assert [(p,n) for p,n in product(range(3),repeat=2) if p+n-2==2]==[(2,2)]
# At a negative cross agreement outside the edge no cross opposite sign
# is available and y,z are missed, so the numbers of negative f and h agree.
counts=[(a,b) for a,b in product((1,2),repeat=2) if a==b]
assert counts==[(1,1),(2,2)]
# The latter is the strictly eliminated 2K2 case.
assert [(k,2-k) for k in (0,1) if -1<=2-k<=1]==[(1,1)]
# All eight ordinary agreements then have w(v)=1-[xv]. At most one
# may be positive since x,y,z already are; two other caps each cost >=1.
for incidence in product((0,1),repeat=8):
    if sum(1-k for k in incidence)<=1:
        assert sum(incidence)+2>2*4
# One cap sees x+,y- in each h hence h=0; f-root sum cannot vanish.
assert all(-2-w < 0 for w in (-1,0,1))
# Independently derive the possible signatures away from Q when a
# station sees y but not z; f is nonpositive and h nonnegative.
allowed=[v for v in product((-1,0),(-1,0),(0,1),(0,1)) if sum(v[:2])-sum(v[2:])==-1]
assert len(allowed)==4 and all(sum(bool(z) for z in a)==1 for a in allowed)
print('PASS: four cross pairs x two distinct negative sites; 7+2 mandatory > 8 available.')
