# A one-sided alternating cap triangle leaves only five contact cases

Research progress, 2026-12-20. Zhang, Yongxian.

No saturation or triangle-spread hypothesis is used. Let T be a triangle in an SRG(99,14,1,2) with a transversal six-cycle v_0,...,v_5 (physical colors modulo three). Let e_i be the unique third vertex on edge v_i v_(i+1); it is far, since inter-wing matchings are perfect. Suppose e_0,e_2,e_4 form a triangle. Write b_j=e_(2j) and r_j for the root of v_j's wing. On S={v_0,...,v_5,b_0,b_1,b_2,r_0,r_1,r_2} the known edges are the six v_i v_(i+1), six b_floor(i/2) v_i, six r_(i mod 3) v_i, and the two triangles on the b's and on the r's. This is a four-regular 12-point core with 24 edges.

Write G=3I−A+J/9 and f=G1_S. Since G²=7G and G1=0, the presence of j additional internal edges gives ||f||²=7(36−2(24+j)+16)=28−14j. Each entry is 1/3 modulo one; the neutral norm lower bound follows from (f_i−1/3)(f_i+2/3)≥0. Summed, it gives ||f||²≥22, so j=0. The induced core is exact.

All S coordinates of f are 1/3, and outside, a site z with d contacts into S has f_z=4/3−d. Thus the total of (d−1)(d−2) on the 87 outside sites is six. A word has d≤4 and, since every distinct pair in it still needs positive common-neighbor quota K_ij=12δ_ij+2−D_ij−(D²)_ij, and 1_{i∈w}+|N_D(i)∩w|≤2, the elementary word enumeration leaves respectively 1,12,33,17,0 at sizes 0,1,2,3,4. Thus exactly three sites have an empty or triple word.

For the sharpening put s=f+(2/3)1. Then (A+4I)s=12 because Af=−4f and (A+4I)1=18. Thus s=1 on S, s=2−d off S. At any triple-word site y, its 14 neighbors must have s-sum 16. Its three known neighbors in S contribute three; its eleven outside neighbors must supply thirteen. Only empty words have s>1, namely two each, so y requires at least two empty-word neighbors. There are therefore only two profiles: three empty words and no triple; or two empty words and a single triple word, adjacent to both empties. In the latter case all nine of its other outside neighbors have singleton words.

Naming the 12 points v_i=i, b_j=6+j, r_j=9+j, the 17 legal triple supports are listed by the script. Given an exceptional multiset E, the complete ordinary double- and singleton-contact tallies are fixed by n_ij=K_ij−#{w∈E:i,j∈w} and n_i=K_ii−Σ_j n_ij−#{w∈E:i∈w}. All 18 possibilities (one all-empty bank, 17 choices for the only triple) pass these integer count equations; this is not a graph count.

The six rotations/reflections preserving the selected even matching give four triple orbits: (0,2,4), (0,2,5), (0,5,7), (0,7,9), in addition to the all-empty bank. They are coordinate relabelings, not automorphisms of the hypothetical graph. Thus it suffices to extend five explicitly known unsigned contact tallies. Their joint exterior adjacency remains unproved at this point. The standard-library checker below reconstructs D and the quotas, enumerates all allowed supports and verifies every entry of every claimed contact tally.

## Exact checker

```python
"""Enumerate necessary complete 12-core contact tallies; no graph is asserted."""
from itertools import combinations, combinations_with_replacement
from collections import Counter

V = range(12)
N = [set() for _ in V]
def edge(i,j):
 N[i].add(j);N[j].add(i)
for i in range(6):
 edge(i,(i+1)%6);edge(6+i//2,i);edge(9+i%3,i)
for t in [range(6,9),range(9,12)]:
 for i,j in combinations(t,2): edge(i,j)
def quota(i, j):
    return 12 * (i == j) + 2 - (j in N[i]) - len(N[i] & N[j])

def local(word):
    return (all(quota(i, j) > 0 for i, j in combinations(word, 2)) and
            all(int(i in word) + len(N[i].intersection(word)) <= 2 for i in V))
words = [v for size in range(5) for v in combinations(V, size) if local(v)]
assert Counter(map(len, words))=={0:1,1:12,2:33,3:17}
exceptional=[v for v in words if len(v)in(0,3)]
sym=[]
for s in [-1,1]:
 for r in range(6):
  if (r-int(s<0))%2:continue
  f=tuple((r+s*i)%6 if i<6 else 6+((r+s*2*(i-6)-int(s<0))%6)//2 if i<9 else 9+(r+s*(i-9))%3 for i in V)
  assert all(set(f[j]for j in N[i])==N[f[i]]for i in V)
  sym.append({v: tuple(sorted(f[i]for i in v))for v in exceptional})
pairs = list(combinations(V, 2))
def tally(e):
    count = Counter(e)
    for i, j in pairs:
        count[i,j] = quota(i,j) - sum(i in t and j in t for t in e)
        if count[i,j] < 0: return None
    for i in V:
        count[i,] = quota(i,i) - sum(count[p] for p in pairs if i in p) - sum(i in t for t in e)
        if count[i,] < 0: return None
    assert sum(count.values()) == 87
    assert all(not n or local(w) for w, n in count.items())
    # Independent recomputation from the complete contact tally.
    assert all(sum(n for w, n in count.items() if i in w and j in w) == quota(i,j)
               for i in V for j in range(i,12))
    return count
print("triple supports", [w for w in words if len(w)==3])
banks=[((),(),t) for t in exceptional]
assert all(tally(e) is not None for e in banks)
reps=[e for e in banks if e==min(tuple(sorted(f[t]for t in e))for f in sym)]
print("all 18 nonnegative; canonical exceptional cases:", reps)
assert len(banks)==18 and len(reps)==5

```


## The same reduction for any induced 12-point 4-regular core

The projection argument uses only 12 core sites and 24 internal edges, not the ring. For any induced 4-regular 12-point core, the outside norm excess is six. An outside vertex with at least five core contacts would by itself exceed it. If an outside vertex has four contacts, its excess is six, so it is the only exceptional vertex. Then s=−2 at that vertex and every neighbor has s≤1, contradicting the required neighbor sum 12−4s=20 at degree 14. Hence the only exceptional degrees are 0 and 3. The same neighbor-sum calculation for a degree-3 exception forces at least two degree-0 exceptions. There are in total three exceptions; thus either all are empty or exactly one has a three-element contact set and two are empty. The first- and second-moment equations uniquely recover all remaining ordinary tallies. Therefore a fixed induced 12-point 4-regular core has at most 1+binom(12,3)=221 complete contact tallies even before symmetry or compatibility pruning. These are necessary tallies, not exterior graphs. The cuboctahedron itself supplies another 4-regular 12-point core when the hypotheses of its separate note hold.
