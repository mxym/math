"""Incidence check for three Fano fields on the same four groups.
The structural inputs are given in README.md. No SRG is simulated.
"""
from collections import Counter
from itertools import combinations, product
if not __debug__:
    raise RuntimeError("assertions required")

def pairs(tips):
    return {tuple(sorted((u,v))) for u,v in combinations(tips,2) if u//2 != v//2}

U, X = set(range(8)), set(range(8,14))
I = range(3)
def matchings(V):
    if not V:
        yield frozenset()
        return
    x = min(V)
    for y in V-{x,x^1}:
        for m in matchings(V-{x,y}):
            yield m | {(x,y)}

free = list(matchings(X))
seen = 0
for triple in product(free, repeat=3):
    if any(a & b for a,b in combinations(triple,2)):
        continue
    seen += 1
    Z = pairs(X) - set.union(*(set(m) for m in triple))
    assert len(Z) == 3
    for m in triple:
        for a,b in m:
            demand = [2-(t in (a,b))-((t^1) in (a,b)) for t in range(14)]
            assert sum(demand[:8])==16 and sum(demand[8:])==8
assert len(free)==8 and seen==48

def options(A,B,C):
    # A,B is the square pair. Pairs in the complement of S_i are
    # selected at most once from its far negatives, including all unused pairs.
    S = (A,B,C)
    P = list(map(pairs,S))
    q, = P[0] & P[1]
    assert not set(q) & C
    rows = []
    for i in I:
        opt = set()
        labels = list(pairs(U-S[i]))
        for z in range(1<<len(labels)):
            chosen = {v for r,v in enumerate(labels) if z>>r & 1}
            # On overlapping home positives both far incidences are forced.
            if any(len(chosen & P[j]) + 2*len(P[i] & P[j]) != 2
                   for j in I if j!=i):
                continue
            # Exactly two far contacts per other axis, plus any used Z.
            for e in range(4):
                if len(chosen)==2*2+e:
                    opt.add((e, int(q in chosen)))
        rows.append(opt)
    assert rows==[{(0,0)}, {(0,0)}, {(0,0),(0,1),(1,0)}]
    for (e0,_),(e1,_),(e,m) in product(*rows):
        # Z misses A,B. Z alone cannot overfill either intersection of size 2.
        if 3-e>2:
            continue
        assert e==1 and m==0
        # q is blind to C. Mark its two A-far neighbours,
        # and the A-far sites blind respectively to B and C.
        for nbrs in combinations(I,2):
            for b,c in product(I,repeat=2):
                if b in nbrs or c in nbrs:
                    continue
                if 3-e+(b==c)<=2:
                    return True
    return False

stats = Counter()
words = [set(w) for w in product(*[(2*i,2*i+1) for i in range(4)])]
for s in combinations(words,3):
    common = [len(a&b) for a,b in combinations(s,2)]
    if max(common)>2:
        stats['too many tips']+=1
    elif min(common)==0:
        stats['red same key']+=1
    elif min(common)==2:
        assert len(set.intersection(*s))<2
        stats['three distinct squares']+=1
    else:
        assert sorted(common)==[1,1,2]
        i,j = next((i,j) for i,j in combinations(I,2) if len(s[i]&s[j])==2)
        assert not options(s[i],s[j],s[3-i-j])
        stats['incidence contradiction']+=1
assert sum(stats.values())==560 and stats['incidence contradiction']>0
print("PASS",seen,"ordered far-matching triples;",dict(stats))

