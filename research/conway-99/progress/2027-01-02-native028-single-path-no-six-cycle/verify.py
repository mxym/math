"""Zhang, Yongxian. Necessary mask and degree implications, standard library only."""
from itertools import combinations, product
from collections import Counter

if not __debug__:
    raise RuntimeError("assertions required")

L=Counter({i:n for i,n in enumerate((1,3,4,1,3,1,1,0)) if n})
old=[(1,1),(4,4),(0,1)]
rest=L-Counter(a for edge in old for a in edge)
assert not rest[1]
old.append((2,4))
unused=list((L-Counter(a for edge in old for a in edge)).elements())
assert sorted(unused)==[2,2,2,3,5,6]

def counts(a,b):
    return tuple((a&j).bit_count()+(b&j).bit_count() for j in (3,6))

possible={tuple(sorted(e)) for e in combinations(unused,2) if max(counts(*e))<=2}
assert possible=={(2,2),(2,5)}
for a,b in possible:
    if a&b:  # a path point caps a third matching edge
        assert a==b==2
    else:
        assert b==5 and a==2
        # Among the path and this last edge alone.
        vertices=[set() for _ in range(5)]
        pairs=[(0,1),(1,2),(3,4)]
        pairs.extend((j,i) for j,m in enumerate((a,b),3) for i in range(3) if m>>i&1)
        for x,y in pairs:
            vertices[x].add(y);vertices[y].add(x)
        assert len(vertices[1]&vertices[4])==3

hits=list(map(lambda pair:counts(*pair),old))
assert hits==[(2,0),(0,2),(1,0),(1,2)]
assert sum(bool(m&2) for e in old for m in e)==1
occupied=16-(2*1+2*2)
single=sum(v==1 for r in hits for v in r)
assert occupied==10 and single==2
assert 4*7+2*4-4*6+1==13
budget=2*(7-1)-2
solutions=[i for i in range(4*6+1) if 13+i<=2*occupied-single and 15-i<=budget]
assert solutions==[5]
assert 15-5==budget and 13+5==2*occupied-single
# Each endpoint needs three of the six residuals, at most two among the first five.
options=[set(t) for t in combinations(range(6),3) if len(set(t)&set(range(5)))<=2]
assert len(options)==10 and not any(a.isdisjoint(b) for a,b in product(options,repeat=2))
print("PASS: both signatures impossible on a single-path 028.")
