# A sharp root cap-credit balance for the ordinary 016 deck

Zhang, Yongxian. In the rank-38 fourth entry with true 125, **without 228 or 230** (and without true 018,026), write D for the ordinary unoriented 016 population. This is a necessary geometrical condition, not an exclusion of the support or of D=259. A zero-product pair having four shared sites is called Z; its common graph is two independent edges.

Fix a vertex p. Write d_p for the number of 016 lines on its support, u_p=42−d_p. For each of its 84 nonneighbors q, the actual common neighbors of p,q are A,B. The same-shore 016s containing p,q (oriented p,q positive) consist of a,b single-cap lines through only A or only B, and s full lines through both. Opposite-shore carriers are oriented p positive, q negative; let t≤2 denote their number. For this slot define z to count mixed pairs (one of its s full lines and one of its t opposite carriers) that are Z. Define z_p as the sum of z over q. Thus sum_p z_p≤8 Z: a physical four-site zero pair gives exactly four diagonals with a same/opposite mixed intersection, and every diagonal has two ends. A same-shore participant need not be full, so this is an upper bound.

A credit is an ordered choice of an opposite carrier g and an actual common cap A or B at which at least one neighbor of p or q in g is itself adjacent to that cap. These are the eight **tips** in g: the four g-neighbors of each root, necessarily all distinct, none adjacent to both p,q (g's shores are independent). Write h for the number of credits on this slot, k for the total number of tip occurrences that are actual edge caps of the square pAqB. Each edge on the square has a unique triangle cap. All four such cap vertices are distinct: a coincidence would give one of the square diagonals a third common neighbor, or an adjacent pair two common neighbors. A tip is an edge cap if and only if it is counted in one such credit, so h≤k≤2h. All sums below are over the actual graph, not over possible cap layouts.

## Why there are exactly 2d_p credits

Outside one ordinary 016, the 8 height-two vertices H see two points of each shore; 64 exterior vertices see one per shore and 11 see none. Each 016 root sees exactly two H vertices: the two same-shore deficiency pairs through it have internal common-neighbor count one and are completed by distinct H. The conventional C8 ordinary core rows are (53,77,83,106,154,166,169,212). The two neighbors of H in either shore form such a deficiency pair. The induced graph on its four support neighbors is a matching (the full link of H is seven independent edges). Of the 64 possible products of positive and negative deficiency pairs, 16 have exactly one edge, 32 have two disjoint edges, and the remaining 16 violate the matching condition. In **both** admissible cases, among the opposite nonedges (p,q) in these four points exactly two have at least one endpoint in a matched edge; every one of the four points occurs in exactly one of those two nonedges. These and only these incidences earn credit at H. A height-one vertex can never earn a credit. This proves sum_q h=2d_p, not a count of all raw tip hits (which can be greater).

## The local bill

The s full lines agree exactly on the four square sites, with no other shared support points. Indeed every pair already has four same-sign agreements, so is a pure angle-four pair. Each full line uses exactly two private wings attached to each root of this square (there are ten wings attached to each root); for the two roots p,q, the other 20−4s wings are unused by the full lines. Wings are vertices adjacent to just that one square root. Each of the eight tips of an opposite carrier is either an edge cap or one of these 20 wings. In particular s≤5.

If t=2, the opposite carriers share **at most one tip**, over both roots and including caps. Orient them p positive, q negative. Their product cannot be zero (a zero pair cannot agree on opposite nonadjacent roots, as shown in the 127 inverse) or negative (two opposed sites in the acute orientation would require 228, unless a zero pair). For a one- or two-pair the only shared agreements are the two given roots; a shared tip would be an additional agreement. For a four-pair, the four shared points have two of each sign and their induced graph is a single edge, two-star or square. An opposite-shore nonedge in that four-site graph can touch at most one remaining point by a pair of root-tip edges in total; two would create a 2K2 or a four-vertex path. Thus for r=1 if t=2 and r=0 otherwise, at most 20−4s+r unused wing occurrences can be hit, and k≤4+r.

Each full line and opposite carrier share at most one tip unless their pair is Z, in which case at most two. Indeed p,q are in their mixed intersection (one agreement and one opposition), excluding pure pairs; among the no-228 types, K1 has just one further site, the two-site zero has none, the four-site zero has two. Let v be the number of mixed full/opposite pairs sharing no tip (O2 or a nonedge K1); a Z on this diagonal has two tips because its shared edges give one incident to each root. The total cap/wing budget yields
```
8t ≤ k + (20−4s+r) + s t + z − v .
```
For s=5 there are *no* spare wings, so the term in parentheses is zero, not r. In particular **s=5,t=2 forces z≥1+v** since k≤5. For t=2, the general bill and k≤2h give 2h+z−v≥2s−5, hence h+z≥(s−2)_+ by integrality. For t=1, 2h+z≥3s−12, yielding h+z+2≥(s−2)_+ for s≤5. For t=0 use s≤5. Consequently each slot has a nonnegative integer balance
```
W(p,q)=h+z+2(2−t)−(s−2)_+ ≥ 0 .
```

## The global identity and equality structure

By the [single-cap theorem](https://github.com/mxym/math/commit/2a70c124595dfea2a5cb085c2fa5141ee0f67101), a+b≤2(2−s)_+, with equality only a=b=(2−s)_+. The ordinary C8 deck has 2 single and 5 full diagonals through each support root on its own shore and 4 nonadjacent opposite-shore roots. Therefore sum(a+b)=2d_p, sum s=5d_p and sum(2−t)=4u_p. Write
```
L_p = sum_q (2−s)_+ − d_p ≥ 0 .
L_p + sum_q W(p,q) = z_p + 12 u_p .
```
The identity uses (s−2)_+−(2−s)_+=s−2 and the 84 nonneighbors. Summing over p gives a global upper budget 8Z+12(4158−16D) for the total of the two nonnegative left-hand terms (sum_p d_p=16D). At D=259 the second term is 168. This counts only actual four-site mixed zero pairs, not the large stock of all null pairs and not every non-K1e contact.

If p is saturated (d_p=42) and z_p=0, **all 84 slots attain equality**. This does not require assuming that every mixed pair is an edge K1. Every t=2, s≤4, h=(s−2)_+, and a=b=(2−s)_+. In particular the s=0 slots have two distinct single lines at each cap; the s=1 slots one per cap; s≥2 has no singles. At s=2,3,4 we additionally have v≤1 (substitute the forced h in the local bill). Writing n_j for the number of slots with s=j at p gives
```
2n0+n1=42,       n3+2n4=84,       n2=n4+n0−42.
```
A saturated root or a 2+2 slot need not by itself yield a contradiction. These conditions constrain any completion; the upper price cannot be independently added to other prices using the same Z pairs.

Prior mixed-pair classification and 127 inverse: [physical mixed fee](https://github.com/mxym/math/commit/fea603f674ca1378c6797e22268a202fe6213541). Replay `python3 -IB verify.py` (standard library); it checks the H diagrams, four-product embeddings and all relaxed integer slot inequalities. No search or independent rank/nonexistence claim is made.