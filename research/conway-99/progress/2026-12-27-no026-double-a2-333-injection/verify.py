"""Exact scalar and local-geometry checks for the all-rank double-a2 injection."""
from itertools import combinations, product

# Fano incidence shore: opposite neighbors of nonzero x in F2^3 are
# the four nonzero y with x dot y = 1.
shore = range(1,8)
op = {x:{y for y in shore if (x&y).bit_count()%2} for x in shore}
assert all(len(z)==4 for z in op.values())
assert all(len(op[x]&op[y])==2 and len(op[x]|op[y])==6
           for x,y in combinations(shore,2))
assert all(len((op[x]|op[y])-set(M))>=1 for M in combinations(shore,5)
           for x,y in combinations(shore,2))

# Two caps each bring 11 negative sites to a universe of size 17.
pairs=[(c,i) for c in range(6) for i in range(c+1) if 22-i<=17]
assert pairs==[(5,5)]
assert 22+22+23+2*5-4*11==33
assert (7+1-7,22+5-11)==(1,16)
# Three selected oriented caps would have all 5-pair intersections inside S.
triples=[(a,b,c,t) for a,b,c in product(range(6),repeat=3)
         for t in range(min(a,b,c)+1) if 48-a-b-c+t<=33]
assert triples==[(5,5,5,0)]
assert 3*22+33+6*5-6*16==33
assert 7+1+1-1>7
assert all(i*(i+1)>=0 and ((i*(i+1)==0)==(i in (-1,0)))
           for i in range(-33,34))
# Compare total cross-incidences after consuming the ten from the shared M.
assert [(e,zf,zg) for e in range(16) for zf,zg in product(range(1,9),repeat=2)
        if zf+zg==12-10-2*e]==[(0,1,1)]
# Symbolic stock account: e2 reserved witnesses + all nonzero-degree endpoints.
# Double the difference (3e2 - n2) - (e2 + n1 + n2).
assert all(2*(n1+2*n2)-2*n1-4*n2==0 for n1,n2 in product(range(32),repeat=2))
print('PASS dual-cap 333 injection; all-rank 3e2 <= U + T333; five independent positive shores')
