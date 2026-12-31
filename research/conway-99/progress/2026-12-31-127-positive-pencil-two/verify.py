from itertools import combinations,product
from math import comb
# Counts of nonisolated components, ignoring the unconstrained isolated vertices.
# Edge, P3, P4, claw: respectively (E,V,W).
cols=[(1,2,0),(2,3,1),(3,4,2),(3,4,3)]
def dist(t):
 return tuple(sum(k*c[i]for k,c in zip(t,cols))for i in range(3))
allrows=[(t,dist(t))for t in product(range(9),repeat=4)]
assert min(v for t,(e,v,w) in allrows if e==5)==7
assert min(w for t,(e,v,w) in allrows if e==5 and v<=7)==3
assert 7+24+(12-2*(11-7))==35>33==36-3
assert (16+16-16)//2==8
# Check every three-leaf exterior mask possibility, independent of inner signs.
T=set(range(3)); ss=[set(c)for k in range(2,4)for c in combinations(T,k)]
kept=[a for a in product(ss,repeat=3)if all(len(x&y)<=1 for x,y in combinations(a,2))]
assert len(kept)==6 and all(all(sum(i in s for s in a)==2 for i in T)for a in kept)
for t in range(4):
 mx=max(w for z,(e,v,w)in allrows if e==5+t and v<=19 and z[3]<=1 and w<=17-5*t)
 assert mx==[4,5,5,2][t]
 Q=17-5*t-mx
 assert Q>=max(13-6*t,12-5*t,6-2*t)
# Off independent shores of 12+12: each shore's 12 vertices have 10 neighbors off S.
assert [v for v in product(range(76),repeat=2) if 7+sum(v)+8==75 and v[0]+2*v[1]+3*8==120]==[(24,36)]
assert 18*44==99*8
print('PASS two sizes; min 7 nonisolates / W>=3; 35>33; 6 star assignments; 4,5,5,2; 44-site receipt')
