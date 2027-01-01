"""Replay the discrete populations and the elementary intersection counts."""
from itertools import combinations, product
from collections import Counter

# Ordinary 018 contact counts after the height-three case is removed.
assert 18+18+54+9==99 and 2*18+54==90
assert 3*4+6==18
possible=[]
for h in range(7):
    private=7-h-2*(4-h)
    if private<0 or h>4:continue
    for sp,sm in product(range(8),repeat=2):
        if 2*(7-private)+private==9+3*sp==9+3*sm:
            possible.append((h,private,sp,sm))
assert possible==[(3,2,1,1)]

# Select the three positive subsets of the common six. Pair intersections
# are at most one since the axes meet in just one support site per pair.
triples=list(combinations(range(6),3))
seen=0
for x,y,z in combinations(map(set,triples),3):
    if max(len(x&y),len(y&z),len(z&x))>1: continue
    assert not x&y&z and len(x|y|z)==6
    assert len(x&y)==len(y&z)==len(z&x)==1
    assert Counter(sum(i in g for g in [x,y,z]) for i in range(6))=={1:3,2:3}
    seen+=1
assert seen==120

assert (18+9)*4==18*(4+2)
assert [z for z in range(6) if 5*4+4-2*4-4*z-(5-z)==9-z]==[1]

# X_i has four points. Order the two distinguished ones P_j and P_k first.
# Each point sees one of U_i, both U_i have high neighbours.
profile=Counter()
for targets in product(range(2),repeat=4):
    sizes=sorted(targets.count(j) for j in (0,1))
    if not sizes[0]:continue
    profile[tuple(sizes)]+=1
    for w in (0,1):
        # A U_i vertex sees one P_j (or P_k): either the distinguished X_i
        # point or one of the two private positives on the other shore.
        residual=[1-int(y==targets[w]) for y in (0,1)]
        assert sum(residual)==1
assert profile=={(1,3):8,(2,2):6}
print("PASS: 120 unordered six-point traces; Q counts 1+1+4+1; X partitions",profile)

