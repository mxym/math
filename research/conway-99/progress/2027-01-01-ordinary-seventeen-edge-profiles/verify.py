"""Check the local 17-through-edge arithmetic in an SRG(99,14,1,2)."""
from itertools import combinations_with_replacement, combinations, product
from collections import Counter

def pairings(xs):
    # Unlabelled pairs of prescribed deviations; try every multiset, ignoring
    # feasibility in the twelve-slot triple system.
    if not xs:
        return {()}
    a=xs[0]; result=set()
    for j in range(1,len(xs)):
        if j>1 and xs[j]==xs[j-1]: continue
        for S in pairings(xs[1:j]+xs[j+1:]):
            result.add(tuple(sorted(((a,xs[j]),)+S)))
    return result

# If one occurrence count c is at least two then its tip and the other
# bank's corresponding tip have the same occupancy. Otherwise both <=1.
for c,d,m in product(range(6),repeat=3):
    if c!=d and max(c,d)>=2: continue
    R=4*(c-4)-1+(m-4)-(d-4)
    if c<=2: assert R< -4

feasible=set()
for z in combinations_with_replacement((-1,0,1),12):
    if sum(z)!=3:continue
    for p in pairings(z):
        delta=[3*a-1+b for x,y in p for a,b in ((x,y),(y,x))]
        assert sum(delta)==0
        for t in range(5):
            if max(map(abs,delta))>t:continue
            if sum(max(0,x) for x in delta)>2*t:continue
            if any(a*b>0 and abs(a)+abs(b)>t+1 for i,a in enumerate(delta) for b in delta[:i]):continue
            norm=2+2*sum(x*x for x in z)+2*t
            if norm<14:continue
            if norm==14:
                assert norm+4*14>17*4
                continue
            feasible.add((z.count(-1),t,p,norm))
assert feasible=={
  (0,4,((0,0),)*3+((0,1),)*3,16),
  (1,4,((-1,1),)+((0,0),)*2+((0,1),)*3,20)
},feasible
print("Remaining (defects, remote singles per sign, private mates, norm):")
for v in sorted(feasible):print(v)
# Eligible edge incidences of the ordinary core, no assumption on labelling.
core=(43,86,89,101,149,172,178,202)
D={(i,j) for i,j in product(range(8),repeat=2) if core[i]>>j&1}
Q={frozenset(product((a,b),(c,d))) for a,b in combinations(range(8),2)
   for c,d in combinations(range(8),2)}
Q=[q for q in Q if q<=D]
U={e for e in D if sum(e in q for q in Q)==3}
assert len(U)==16 and len(Q)==20
assert Counter(len(q&U) for q in Q)=={2:12,3:8}
assert all(any(e in q and len(q&U)==2 for q in Q) for e in U)
print("PASS two necessary profiles, square multiplicity and one low-use square")

