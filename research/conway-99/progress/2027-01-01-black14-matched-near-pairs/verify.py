"""Verify the matched-end charging argument. No graph samples or solver."""
from itertools import combinations, product
from collections import defaultdict
if not __debug__:
    raise RuntimeError("enable assertions")
def pair(a,b):
    return tuple(sorted((a,b)))
V=range(7)
E={pair(*map(int,t)) for t in '01 02 03 04 12 34 15 35 26 46 56'.split()}
N=[{j for j in V if pair(i,j) in E} for i in V]
gap={p:2-int(p in E)-len(N[p[0]]&N[p[1]]) for p in combinations(V,2)}
assert set(gap.values())=={0,1}
D={p for p in gap if gap[p]}
near={p for p in D if set(p)<=N[0]}
assert len(D)==7 and near=={(1,4),(2,3)} and not near&E
tests=set()
for tri in combinations(V,3):
    if not set(combinations(tri,2))<=E:continue
    p,u,v=tri
    assert p==0
    for b,c in [(u,v),(v,u)]:
        start,=(t for t in N[0]-{b,c} if (N[t]&N[b])-{0})
        end,=N[0]-{b,c,start}
        x,=(N[start]&N[b])-{0}
        y,=(N[end]&N[c])-{0}
        assert y in N[x] and end in N[start]
        assert {pair(start,c),pair(end,b)}==near
        tests.add((pair(start,c),pair(b,x)))
        tests.add((pair(end,b),pair(c,y)))
assert len(tests)==4 and all(x in near and y in D-near for x,y in tests)
def all_matchings():
    pairs=list(combinations(sorted(D),2))
    for n in range(3):
        for M in combinations(pairs,n):
            if len(set().union(*M))==2*n:yield set(M)
seen=0
masks=defaultdict(set)
for M in all_matchings():
    seen+=1
    endpoints=set().union(*M)
    if tuple(sorted(near)) in M:
        paid=list(near) # a six-cycle on each of the two triangles
    else:
        paid=[x for x,y in tests if pair(x,y) in M]
    assert len(paid)==len(set(paid)) and set(paid)<=near&endpoints
    # Arbitrary local labelling of the ends of the physical D edges.
    # Distinguish their identities across all three shores, not the label 14 or 23.
    for s in combinations(range(2*len(M)),len(near&endpoints)):
        masks[len(M)].add(tuple(int(i in s) for i in range(2*len(M))))
assert seen==127
cost=[]
for m in range(3):
    high=0
    for p in product(masks[m],repeat=3):
        used=list(map(sum,zip(*p)))
        if 3 in used:continue
        if m==2 and used.count(2)>1:continue # cited saturation theorem
        high=max(high,sum(used))
    cost.append(24-high)
assert cost==[24,20,19]
for a,b,x,y,z,r in product(range(2),repeat=6):
    B=b+3*(x+y+z)
    assert 3*(4*a+8*b+24*x+20*y+19*z+6*r)==19*B+18*r+12*a+5*b+15*x+3*y
stock=99*14//6*36
assert stock==8316
# Smallest possible number of two-shore fields at given B is B mod 3.
bound=max(b for b in range(3*stock//19+1) if 19*b+5*(b%3)<=3*stock)
assert bound==1312
print('PASS',seen,sorted(tests),cost,bound)
