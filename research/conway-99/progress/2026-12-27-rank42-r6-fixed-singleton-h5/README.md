# Fixed singleton at rank six: its exceptional neighborhood has at most five vertices

Zhang, Yongxian

This is the selected rank-42 determinant-49 N333=412, E=C212, (35,1,36,6) single-anchor case, specifically t=1. In the notation of 0d0ab7f0 the sole ordinary neighbor c of the positive anchor p is fixed by f. Let X be the 36 exceptional vertices, Y=X union {c}, and h=|N(c) intersect X|. We prove **3<=h<=5**, strictly excluding the previous h=6 possibility. The entire t=1 case is not excluded. The 47 unexcluded paired spectral slices of the parent decrease to 39; the eight fully excluded slices, listed as (e_X,T_X,e_Y,T_Y,h), are
```
(109,7,112,8,3)   (108,7,112,8,4)   (108,7,113,9,5)
(108,8,112,9,4)   (109,9,114,11,5)  (111,10,116,12,5)
(109,8,115,11,6)  (110,9,116,12,6).
```

**Coupled stars.** In SRG(99,14,1,2), the 14 neighbors of any center induce seven disjoint edges. Every external row occupies exactly one pair of nonmatched neighbors; every such pair is occupied exactly once. The stars N(p),N(c) intersect in the unique point u*. Inside N(p) it is c's mate and inside N(c) it is p's mate. The six positive sites are independent, c is the only negative outside X, every other ordinary site neutral, and there is exactly one negative-negative edge. The five possibilities for that edge relative to p are: c-u*, two other negative locals, c-remote, one negative local and one remote, or two remote negatives. Local means in the 13 X-neighbors of p and remote means in the 22 non-p-neighbor X-sites.

In N(p), six sites are negative (including c) and eight neutral. The c-u* pair is fixed, and the numbers of negative-negative, negative-neutral and neutral-neutral pairs among the rest are then forced by the above five cases. In N(c), if c has a negative neighbor there are three positives, otherwise two. Distinguish p+, u*, remaining positives, remaining X negatives, remaining X neutrals and ordinary neutrals, separating them even for equal signs. Once p-u* is fixed, enumerate every multiset of the other six pairs; forbid positive-positive pairs and require exactly T_Y-T_X pairs that are entirely in X. That last number counts the triangles introduced by c. This is an exhaustive enumeration without labeling equal types.

For every scalar row in the paired spectral system of 0d0ab7f0, decorate it simultaneously with both radial slots. Each slot counts contacts with the exact named categories of the relevant 14-neighborhood, so the two readings of contact with their common site u* must agree. Contacts to p and c coincide with the original row adjacency flags. Contact with A=X intersect N(c) is just the total over X categories of the c star. For each physical vertex, when combining its two known neighbor multisets, count u* only once: positive and negative contributions must fit the vertex's B,N budgets, known neutral X sites plus all B+N-[adjacent to c] fit its X degree, and its known ordinary neighbors including c fit its ordinary degree. In case of a negative edge from a remote point to c or a negative local, that actual contact must occur. The program retains the parent four simultaneous moments/open-pair prices; it enforces true multiplicities of the p and c radial slots, half-edge counts, common-neighbor and two-walk identities for every pair of named station categories, and the number of negative-edge endpoints in each region. Every graph realizes precisely such a nonnegative table, even though feasible relaxed tables need not be graphs.

**Verification.** Requires Python, NumPy and SciPy sparse, no LP solver. Use the following sibling progress directories from the repository:
```
python3 verify.py \
  ../2026-12-26-all-minus4-six-at-least33 \
  ../2026-12-27-fullstar-open-ladder \
  ../2026-12-27-rank42-e212-r6-fixed-singleton
```
For the third argument use the directory from commit 0d0ab7f0 containing verify.py and joint37.b64. The previous 47 rows are recomputed from their spectral tuples, not pasted as input. The checker exhausts 210 combined diagrams, checks all 118 stored separating prices with exact inequalities and an overflow guard, and records the other 92 as unexcluded, not as witnesses. Of the old h=3,4,5,6 slices (11,19,15,2), respectively (10,17,12,0) remain.
