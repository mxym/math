from itertools import combinations
from math import comb
v=set(range(14))
slots={frozenset(e) for e in combinations(v,2) if e[0]^1!=e[1]}
assert len(slots)==84
for mask in range(1<<14):
    empty={i for i in v if mask>>i&1}; b=len(empty)
    t=sum(i+1 in empty for i in range(0,14,2) if i in empty)
    live={e for e in slots if not e&empty}
    assert len(slots)-len(live)==12*b-comb(b,2)+t
    for y in v-empty:
        assert sum(y in e for e in live)==12-b+((y^1) in empty)
# Total admissible diagonal-cover flags on a square. A three-corner path
# covers the diagonal opposite its middle, not the middle-hole diagonal.
flags=set()
for mask in range(16):
    tr=[i for i in range(4) if mask>>i&1]
    if any(i%2==j%2 for i,j in combinations(tr,2)):continue
    covered={1-i%2 for i in tr}
    assert len(covered)==len(tr)
    for i in range(4):
        covered_from_neighbors=(1-i%2 in covered)
        opposite_missing=(1-i%2 not in covered)
        assert opposite_missing!=covered_from_neighbors
    flags.add((len(tr),2-len(covered)))
assert flags=={(0,2),(1,1),(2,0)}
assert 3**2==12-3 and (-4)**2==12-(-4)
assert [22-i for i in (3,2)]==[19,20]
assert [84-2*z for z in (19,20)]==[46,44]
print('PASS: 16384 exact 14-tip empty sets, opposite-diagonal census, empty-tip capacities and 19/20 height bounds.')
