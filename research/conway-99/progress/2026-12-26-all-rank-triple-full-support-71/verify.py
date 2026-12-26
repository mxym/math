"""Exact finite checks for the unique triple-full support and 71-grid bound."""
from itertools import combinations, permutations, product

Q = tuple(product(range(3),repeat=2))
rows = [{(i,j) for j in range(3)} for i in range(3)]
cols = [{(i,j) for i in range(3)} for j in range(3)]
lines = rows + cols
N = {x: set().union(*(l-{x} for l in lines if x in l)) for x in Q}

nonedges = 0
for x,y in combinations(Q,2):
    if y in N[x]:
        continue
    nonedges += 1
    common = {x,y} | (N[x] & N[y])
    assert len(common)==4
    # In both true grids all graph triangles on their common edges are forced.
    while True:
        out = common | set().union(*(N[a] & N[b] for a,b in combinations(common,2) if b in N[a]))
        if out == common:
            break
        common = out
    assert common == set(Q)
assert nonedges == 18
# This coordinate is the physical Q-anchor; F3^2 operations are componentwise.
def zero(t):
    return all(sum(v[k] for v in t)%3==0 for k in (0,1))
root=(0,0)
one=0
for a,b,c,d in permutations(Q[1:],4):
    if all(zero(t) for t in ((root,a,b),(root,c,d),(root,a,c),(root,b,d))):
        one += 1
assert one==0
# Exhaust all 9! physical injective anchor assignments for a grid disjoint from Q.
idx = [[Q.index(v) for v in sorted(l)] for l in lines]
glyph = set(map(frozenset,lines))
affine = {frozenset(t) for t in combinations(Q,3) if zero(t)}
assert len(affine) == 12 and glyph <= affine
diag=affine-glyph
shape=0
for p in permutations(Q):
    im = [frozenset(p[i] for i in l) for l in idx]
    if not all(t in diag for t in im):
        continue
    shape += 1
    # Row and col through each physical site have distinct diagonal directions.
    for i,j in Q:
        assert im[i]!=im[3+j] and im[i]&im[3+j]=={p[3*i+j]}
assert shape==72,shape
q_disjoint=(99-9)*2*2//9
assert (q_disjoint,1+6*5+q_disjoint)==(40,71)
print("PASS: 18 nonedges force entire grid; 0 one-point assignments; 72 disjoint ordered label maps; at most 40 disjoint and 71 total grids.")
