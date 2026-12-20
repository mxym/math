# Exact exception tally for a ten-partner cuboctahedron

Research progress, 2026-12-20. Zhang, Yongxian.

Hypothesis and the explicit 15-vertex core S are in the [cuboctahedron note](2026-12-20-ten-partner-cuboctahedron.md). For its adjacency D, let K=12I+2J−D−D². An outside vertex has a contact word w⊆S. If i,j∈w are distinct, then K_ij≥1. For every i∈S the number 1_{i∈w}+|N_S(i)∩w| is at most 2 (adjacent pairs may have only one common neighbor). For d=|w| the preceding squared-norm argument gives ∑_{outside}(d−1)(d−2)=6. Thus words have size at most four. Direct enumeration of the two displayed integer tests yields 1,15,54,41,0 words of sizes zero through four. This is not an extension test by itself.

Exactly three of the 84 outside points must have either empty or triple contact; all others have one or two. For a multiset E of these three exception words, repeated words included, fix each size-two multiplicity at n_ij=K_ij−#{e∈E:i,j∈e}. Fix the singleton numbers n_i=K_ii−∑_{j≠i}n_ij−#{e∈E:i∈e}. This exhausts every unknown contact count. Reject negative values. Use all six rotations and six reflections of the cycle on v_i, preserving cap and root incidence. No automorphism of the full graph is postulated: they act only as relabelings of this given core. The accompanying standard-library program enumerates and rechecks every integer moment for every output. Of 1,192 orbit representatives, 811 have nonnegative tallies: 725,79,6,1 with respectively zero, one, two, three empty words. These are necessary contact tallies, not graphs.

Second exact screen. For each of the three exceptional points y, its neighbors among the other two exceptional points are specified by one of the eight joint edge patterns. For each ordinary point represented by a singleton or double word, the old degree and common-neighbor bound give simple necessary compatibility tests with y: they share at most one S point, neither spends a saturated common-neighbor quota, and any shared core vertex is not already paired with another neighbor of y or of the ordinary point in its local matching. At coordinate i, the ordinary neighbors of y have to supply exactly q_i=2−1_{i∈y}−|N_S(i)∩y|−#{other exceptional z∼y:i∈z}. Their number is h=14−|y|−(number of exceptional neighbors). Exactly ∑q_i−h of them are double words. Treat each allowed double ij as an edge of capacity n_ij on 15 sites. Allocate the specified total edges to meet all q_i, allowing residual q_i to be covered by up to n_i compatible singletons. Enumerating these edge allocations is a bounded degree-matching calculation, not a numerical optimization. The three stars are tested independently except for their common proposed adjacency pattern; no consistency among all ordinary edges is asserted. The standard-library checker yields 315/811 tallies with no feasible pattern; 496 remain, 438 with no empty word and 58 with one. In particular none allow a triple word consisting of three alternating cycle sites. The 496 are not known to have a simultaneous completion.

## Standalone Python 3 reproduction

### Enumerate tallies

```python
"""Enumerate necessary complete 15-core contact tallies; no graph is asserted."""
from itertools import combinations, combinations_with_replacement
from collections import Counter

V = range(15)
N = [set() for _ in V]
def edge(i, j):
    N[i].add(j)
    N[j].add(i)
for i in range(6):
    edge(i, (i + 1) % 6)
    edge(i, 6 + i)
    edge((i + 1) % 6, 6 + i)
    edge(6 + i, 6 + (i + 2) % 6)
    edge(i, 12 + i % 3)
for i, j in combinations(range(12, 15), 2):
    edge(i, j)

def quota(i, j):
    return 12 * (i == j) + 2 - (j in N[i]) - len(N[i] & N[j])

def local(word):
    return (all(quota(i, j) > 0 for i, j in combinations(word, 2)) and
            all(int(i in word) + len(N[i].intersection(word)) <= 2 for i in V))
words = [v for size in range(5) for v in combinations(V, size) if local(v)]
assert Counter(map(len, words)) == {0: 1, 1: 15, 2: 54, 3: 41}
exceptional = [v for v in words if len(v) in (0, 3)]
sym = []
for s in (-1, 1):
    for r in range(6):
        f = tuple((r + s*i) % 6 if i < 6 else
                  6 + (r + s*(i-6) - int(s < 0)) % 6 if i < 12 else
                  12 + (r + s*(i-12)) % 3 for i in V)
        assert all(set(f[j] for j in N[i]) == N[f[i]] for i in V)
        sym.append({v: tuple(sorted(f[i] for i in v)) for v in exceptional})
pairs = list(combinations(V, 2))
def tally(e):
    count = Counter(e)
    for i, j in pairs:
        count[i,j] = quota(i,j) - sum(i in t and j in t for t in e)
        if count[i,j] < 0: return None
    for i in V:
        count[i,] = quota(i,i) - sum(count[p] for p in pairs if i in p) - sum(i in t for t in e)
        if count[i,] < 0: return None
    assert sum(count.values()) == 84
    assert all(not n or local(w) for w, n in count.items())
    # Independent recomputation from the complete contact tally.
    assert all(sum(n for w, n in count.items() if i in w and j in w) == quota(i,j)
               for i in V for j in range(i,15))
    return count
classes = Counter()
for e in combinations_with_replacement(exceptional, 3):
    if e != min(tuple(sorted(f[t] for t in e)) for f in sym): continue
    classes['orbits'] += 1
    if tally(e) is not None:
        classes['nonnegative'] += 1
        classes['with_%d_zero' % e.count(())] += 1
print(dict(classes))
assert classes['orbits'] == 1192 and classes['nonnegative'] == 811

```

### Joint exception-star screen

```python
"""Enumerate necessary complete 15-core contact tallies; no graph is asserted."""
from itertools import combinations, combinations_with_replacement
from collections import Counter

V = range(15)
N = [set() for _ in V]
def edge(i, j):
    N[i].add(j)
    N[j].add(i)
for i in range(6):
    edge(i, (i + 1) % 6)
    edge(i, 6 + i)
    edge((i + 1) % 6, 6 + i)
    edge(6 + i, 6 + (i + 2) % 6)
    edge(i, 12 + i % 3)
for i, j in combinations(range(12, 15), 2):
    edge(i, j)

def quota(i, j):
    return 12 * (i == j) + 2 - (j in N[i]) - len(N[i] & N[j])

def local(word):
    return (all(quota(i, j) > 0 for i, j in combinations(word, 2)) and
            all(int(i in word) + len(N[i].intersection(word)) <= 2 for i in V))
words = [v for size in range(5) for v in combinations(V, size) if local(v)]
assert Counter(map(len, words)) == {0: 1, 1: 15, 2: 54, 3: 41}
exceptional = [v for v in words if len(v) in (0, 3)]
sym = []
for s in (-1, 1):
    for r in range(6):
        f = tuple((r + s*i) % 6 if i < 6 else
                  6 + (r + s*(i-6) - int(s < 0)) % 6 if i < 12 else
                  12 + (r + s*(i-12)) % 3 for i in V)
        assert all(set(f[j] for j in N[i]) == N[f[i]] for i in V)
        sym.append({v: tuple(sorted(f[i] for i in v)) for v in exceptional})
pairs = list(combinations(V, 2))
def tally(e):
    count = Counter(e)
    for i, j in pairs:
        count[i,j] = quota(i,j) - sum(i in t and j in t for t in e)
        if count[i,j] < 0: return None
    for i in V:
        count[i,] = quota(i,i) - sum(count[p] for p in pairs if i in p) - sum(i in t for t in e)
        if count[i,] < 0: return None
    assert sum(count.values()) == 84
    assert all(not n or local(w) for w, n in count.items())
    # Independent recomputation from the complete contact tally.
    assert all(sum(n for w, n in count.items() if i in w and j in w) == quota(i,j)
               for i in V for j in range(i,15))
    return count
from functools import lru_cache
def counts_for_word(e, E, y, b):
    c = e[y]
    Q = {j: 2 - (j in c) - len(N[j].intersection(c)) - sum(j in e[z] for z in E[y]) for j in V}
    if min(Q.values()) < 0: return False
    target = 14 - len(c) - len(E[y])
    doub = sum(Q.values()) - target
    if doub < 0 or doub > target: return False
    def compatible(u):
        if len(set(c).intersection(u)) > 1: return False
        if any(Q[h] == 0 for h in u): return False
        return all(2 - (j in u) - len(N[j].intersection(u)) >= 1 for j in c) and all(
            not N[j].intersection(u) and not N[j].intersection(c) for j in set(c).intersection(u))
    sing = [min(Q[i],b[i,]) if compatible((i,)) else 0 for i in V]
    cap = [max(0,Q[i]-sing[i]) for i in V]
    if sum(cap)>2*doub:return False
    conn = {(i,j): min(b[i,j],Q[i],Q[j]) for i,j in pairs if b[i,j] and compatible((i,j))}
    @lru_cache(None)
    def dfs(i, q, need):
        if min(q) < 0 or need < 0: return False
        if i == 15: return need == 0
        if sum(max(v-sing[j],0) for j,v in enumerate(q) if j>=i)>2*need: return False
        if sum(q[i:])<2*need: return False
        l,h = max(q[i] - sing[i],0),min(q[i],need)
        ed = list(j for j in range(i+1,15) if (i,j) in conn and q[j]>0)
        for size in range(l,h+1):
            for ns in combinations_with_replacement(ed,size):
                if any(ns.count(j)>min(q[j],conn[i,j])for j in ns):continue
                nq=list(q);nq[i]=0
                for j in ns:nq[j]-=1
                if dfs(i+1,tuple(nq),need-size):return True
        return False
    return dfs(0, tuple(Q.values()), doub)
def edges_possible(e, b):
    for v in range(8):
        E=[set() for y in e]
        for i,(y,z) in enumerate(combinations(range(3),2)):
            if v & (1<<i):E[y].add(z);E[z].add(y)
        if any(len(set(e[y]).intersection(e[z]))+len(E[y]&E[z])+(z in E[y])>2 for y,z in combinations(range(3),2)):continue
        if all(counts_for_word(e,E,y,b)for y in range(3)):yield v
C=Counter()
for e in combinations_with_replacement(exceptional, 3):
    if e!=min(tuple(sorted(f[t]for t in e))for f in sym):continue
    b=tally(e)
    if b is None:continue
    v=list(edges_possible(e,b));C[('adj masks',len(v))]+=1
    if v:C[('nonempty by zero',e.count(()))]+=1
    if v and (e[0]in [(0,2,4),(1,3,5)] or any(set(vv).issubset(range(6)) and len(vv)==3 for vv in e)):print('BAD',e,v,flush=True)
print(sorted(C.items()),flush=True)

```
