# Two doubles in a full layer, and the four-double case globally in the first marked model

Author: Zhang, Yongxian.

## Precisely scoped conclusions

Let X be a hypothetical 118-cap in PG(6,3) with every projective four-space containing at most 19 of its points. At infinity take the 46-point H of (0,21201328,55), with actual points a=010120, b=122000 and projection R of rows 000001, 000110, 012122, 101002. As before, the same statement transports using the eight verified marked presentations of this case. The 72 exterior points are written (x,1).

1. For any quotient normal h whose pullback hR annihilates exactly sixteen points of H, any layer hR x=r containing **between 27 and 32** exterior points occupies **at most 24** of its 27 quotient sites. This statement has no assumption on moments or total numbers of doubled sites. It does not assert the existence of such a layer.
2. Additionally suppose that each of the eight 19-cuts of H has its three companions of width 43 and that the projected exterior first and second moments vanish over F₃. Then the projection cannot have **exactly four** doubled sites. In particular, in the first marked case under the earlier hypotheses of mxym/math ba2b483 (all 19-pencils of widths 46,43,43,43; exterior sum a and exterior second moment zero; companions of the 18-cuts in H nonzero on a all of width at most 43), at least **five** projected sites must be doubled by combining the prior exclusions of zero through three with this one.

These are restrictions within the stated model, not a global improvement to the bound on caps in PG(6,3).

## Reduction to an exact layer test

Each fibre has at most two points. For three points above one label their two coordinates along a,b would each have to take all three values, since a and b are forbidden as difference directions. The three-point sum would then be zero. Write S for the linear section of R in sweep.py. The physical choices over y are S(y)+ia+jb, indexed by 3i+j. A pair in one fibre must be in direction a+b or a−b, the two other directions in the kernel. Conversely the two directions are not in H, checked against the actual model.

Consider a subset of 27 points in one layer projecting onto 25 sites. It has two doubled sites, two missing sites and 23 single sites. We will show that such a selection leaves space for at most 39 points in the **other two layers together**. The corresponding results with 26 and 27 occupied sites are the clique bounds of mxym/math 97259d0 and 3baf15c respectively: in both computations the maximum certified number of cliques was 39, not merely less than 45.

For a layer with n points, 27≤n≤32, occupying 25, 26 or 27 sites, take one point from each occupied site, then enough additional actual points to reach 27. The local pair/triple and four-space bounds are hereditary under this selection. Any original exterior point in the other two layers is still available for the outside test on the selected subset. Unselected points in the **same** layer are not counted as outside. The other two layers require 72−n≥40, contradicting the certified bound 39. This proves (1) once the two-double test below is established.

## Physical chart and full coverage

Fix one of the thirty actual projective directions h of type 16. We use no linear symmetry between directions. Choose a first doubled site y and a second y′; let c be the actual midpoint of the first pair. Their nonzero difference y′−y belongs to ker h. With y₀ the first site of residue 1, apply the single affine change to **every** exterior point

    x ↦ ε(x−c) + S(y₀),

choosing ε=±1 so that δ=ε(y′−y) has first nonzero trit 1. This keeps H projectively fixed, maps the entire layer to residue 1 and sends the second site to y₁=y₀+δ. There are (27−1)/2=13 possible δ per direction. The overall sign is not applied to either fibre separately. Pair differences, three-point sums, the numbers in four-spaces and the outside conflict relation are invariant under this change. No claim about preserving a prescribed nonzero first moment in the normalized chart is needed.

The first pair now has centre S(y₀) and one of the two directions; the second uses both directions and every one of the nine possible centres above y₁. These are 2×18=36 configurations for each (h,δ), even where the sign choices differ. Pair indices 0–8 use a+b and indices 9–17 use a−b, each with nine lexicographically ordered centre shifts. The verifier checks every unordered pair directly, all 81 fibre labels for normalizing the first centre, and all oriented δ. It also compares every recorded physical four-point seed with the corresponding two indices. There is no post-normalization fixing of any single point.

## Testing the two missing positions jointly

Reject an initial four-point set with a forbidden difference representing a point of H. A triple among the four would require three distinct labels or three equal labels, neither possible. For each remaining frame consider the 25 other sites. Each may be omitted or used once. Exactly two must be omitted.

* For each site the initial mask of nine lifts removes differences to the four fixed points representing H and all completions of a line with two of those points.
* Binary masks remove forbidden differences and pairs whose negative sum is any one fixed point. During recursion, for a new assignment and a potential future site, if the unique third label is a previously **selected** single, the shift completing the line is removed by linearity of S. The fixed bitset does not include skipped labels. No value left over in a skipped label's array entry is used.
* As in the one-double computation, 121 directions in the five-dimensional layer, each with three residues, give four-space capacities 19 minus the number at infinity and the number in the fixed four points. Their minimum remaining capacity is at least seven by construction, so checks are needed starting when seven singles have already been chosen.
* A state contains the disjoint bitsets live and fixed, the number of skipped sites, remaining domains, strip counts, selected lifts and the pool of outside points. The skipped set is the complement of those two bitsets. Their sizes plus the skipped count sum to 25. If more domains are empty than the number of remaining omissions, this branch is impossible. Otherwise the selected live site may be skipped if a skip is left; it is also tried with every available lift. When all remaining live sites must be skipped, 23 singles have already been selected, so the inner layer is complete. These alternatives partition the possibilities; there is no memoization that could identify different omission choices.

At every leaf, the pool consists of the 486 initial points in the other two layers minus those differing from a selected point in a direction of H. On the remaining physical vertices add a conflict if [u−v] is in H or −u−v is among the 27 selected inner points. Each is a genuine forbidden line. As in mixedouter, two.cpp stores −u−v or a forbidden-difference sentinel in the edge table and tests it against the actual selected 27-point set and the marked sentinel. A greedy partition into pairwise-conflicting cliques is checked as it is built. At most one member per clique can be taken. No cross-fibre symmetry or further unverified deletion is used.

An OPEN result at 45 or more cliques would terminate unsuccessfully. Although the engine only stops at 45, the **recorded and verified maximum over every completed leaf is 39**. The verifier checks this stronger threshold on the complete histograms. No node or time limit event is accepted as a result.

## Accounting and replay

Use Python 3.10+ and g++ with C++17 from the unpacked directory:

    sha256sum -c SHA256SUMS
    python3 -B verify.py --full
    python3 -B physical.py > physical.out && cmp physical.out physical.log

Without --full, verify.py checks physical coverage, terminal shapes and counts, then reruns the direct omission-pair comparison. The full mode additionally replays every native frame and compares the raw logs byte for byte. The original 28-direction serial run had a 180 CPU-second guard between directions (tail28.py); a cold replay uses the same directions.run list without the machine-specific aggregate time guard. The per-configuration budgets and tests are unchanged.

The first frame (0120,0020,0021) is in two.log, the other 12 differences at 0120 in batch.log. The 0011 direction is indexed by pilot.log, the remaining 28 by other28.log, with individual D*.txt files. Every RUN includes the four actual seed points, input hash, node and rejection counts, complete leaf count and clique-count histogram, followed by the actual exit value. DIRECT is the logged physical rejection before launching the native process. The batch code caches geometry but uses the same two.cpp throughout.

* 30×13×36=14,040 fixed placements: 5,250 direct rejections and 8,790 native searches.
* 81,176,984 recursive nodes. Of the native searches, 8,478 have no inner leaf and 312 have at least one.
* 2,635,556 complete inner leaves, each with a clique partition of size at most 39. All are excluded as sources of 40 or more outside points.

For the three nonempty placements in the first frame, control.py also calls the mode that explicitly pre-omits each of the 300 unordered pairs from the 25 labels. This uses the same physical kernel but a different treatment of missing sites, not a wholly independent search. The lists of all 10, 24 and 12 completed leaves, each encoded with both omitted positions, outside vertex count and clique count, agree exactly. controls.txt contains those 46 outcomes, bound to the sorted-list digests in control.log. physical.py reconstructs each one and verifies all physical lines and strip bounds; it independently builds and partitions the outside graph directly in vector coordinates. Its ordering need not give identical clique counts. One complete physical layer and all corresponding cliques appear in physical.log.

## Four doubled sites are impossible under the additional conditions

Suppose d=4 sites are doubled. In the quotient V=F₃⁴ the doubled set D has size four and the empty set E has size 9+d=13. The signed function f=1_E−1_D has sum nine and zero first and second moments modulo three: the projected multiset is 1−f and the full space has zero moments. For a projective direction h define

    g_h(r) = (1/3) Σ_{h(y)=r} f(y),    e(g)=(Σ_r g(r)²−3)/2.

The entries are integers by the residue indicator 1−(h(y)−r)² over F₃. Their sum is three, and a negative entry requires at least three doubles in its layer. Thus every entry is at least −1 and at most one entry can be negative. The corresponding actual exterior count is n=27−3g_h(r).

Let C consist of directions for which at least three doubles are in one layer.

* If D spans an affine three-space, each of its four triples spans a plane annihilated by four projective directions. Exactly one direction annihilates all the differences of D, and any two families intersect just in that one direction since two triples share two points. Hence |C|=1+4·3=13.
* In an affine plane with no three collinear, every triple spans that plane, so |C|=4. If three are collinear then those three give the thirteen directions annihilating that line; all other triples span the plane and contribute no new direction. Four distinct sites cannot all lie on an affine ternary line. In all cases |C|≤13.

Each type 19 row is (1,1,1), by the width-43 companion condition. For a type 16 row, an entry −1 would give n=30, with either three or four doubled labels and hence at least 30−4=26 occupied sites, prohibited by (1). A zero entry gives n=27, and (1) forces at least three doubles in this layer. In particular (0,0,3) is impossible: two disjoint layers would each need at least three doubles. Hence every such row is balanced, or is a permutation of (0,1,2) with energy one and direction in C.

For each of the two type 10 rows all possible sorted triples and energies are

| triple | (1,1,1) | (0,1,2) | (0,0,3) | (−1,2,2) | (−1,1,3) | (−1,0,4) |
|---|---:|---:|---:|---:|---:|---:|
| e | 0 | 1 | 3 | 3 | 4 | 7 |

Two energy-seven rows would each require a layer containing at least twelve actual missing sites, from the entry 4. The two layers would have at least 12+12−13=11 missing sites in common, whereas layers of distinct projective directions intersect in just nine sites. Thus at most one row has energy seven. A row outside C has no negative entry and energy at most three. Consequently the sum of energies is at most |C|+6+3≤22: allow one unit for every direction in C, at most six extra for a type 10 row of energy seven, and at most three extra for the other (or at most three extra each if neither has energy seven).

But with general d the squared sum of f is 9+2d. Counting a point on its own residue in forty directions, and two distinct points in a common residue in thirteen, yields

    Σ_{h,r} g_h(r)² = [40(9+2d)+13(81−(9+2d))]/9 = 144+6d,
    Σ_h e(g_h) = 12+3d.

At d=4 this is 24, a contradiction. This concludes (2) without an enumeration of quadruples.
