# No four-cycle in the physical Fano four-contact graph, at any rank

Zhang, Yongxian

In any hypothetical SRG(99,14,1,2), take any selection of genuine Fano axes up to sign. Join a pair when the absolute value of the scalar product is four. **The resulting graph has no four-cycle.** Together with [the all-rank triangle theorem](../2027-01-02-all-ranks-fano-four-triangle/), this gives girth at least five if a cycle exists. In particular, for every selected family of size F with degrees d and h edges,
~~~
  Σ_{u adjacent to v} d(u) ≤ F−1    for every v,
  Σ d(v)^2 ≤ F(F−1),      4h² ≤ F²(F−1).
~~~
Indeed the neighbors of v have disjoint neighbor sets after removing v, all outside the closed neighborhood of v. Sum over v and apply Cauchy. No conclusion about the existence of the 99-graph, or about bipartiteness, follows from these inequalities alone.

## Why the earlier proof transfers

This is a scope extension of the [rank-38 two-diagonal proof](../2026-12-31-fano-no-four-cycle/), not a different census. The issue is that the older generators also supported other problems with rank-dependent steps. We spell out the hypotheses needed here. The companion verifier physically removes the seven-residue determinant routine and the two larger common-neighbour drivers **before** running the three four-cycle domains. In particular neither the old rank-38 bound on the number of Fano axes on an edge nor the conclusion of the old K₂,₄ calculation is used.

Let the four vertices have diagonals (f,k), (u,v). By the new triangle theorem both diagonals are weak: their absolute products are 1 or 2. This uses the [physical Fano pair restrictions](../2026-12-24-no-orthogonal-fano/#from-eligible-roots-to-all-physical-fano-fields), in particular no orthogonal pair. **This is the step that now holds without fixing the rank.** Up to exchanging diagonals the three domains are 11,12,22.

Here are the other physical inputs.

* At product of magnitude one the aligned supports meet in just one vertex; at two they meet in an edge with one vertex on each shore; at four they meet in an alternating square. These are the [one-common-site theorem](../2026-12-21-fano-angle-one-026-price/) and the [physical pair tables](../2026-12-30-fano-anypair-native/). Only the endpoint matrices in the latter are needed, not its rank-38 estimates for native cocliques. The matrices follow from the [rank-free list of six intersection patterns](../2026-12-29-hoffman-fano-pair/) and the physical shore intersections. The [cheap square exclusion](../2026-12-31-fano-four-no-cheap-edge/) is rank-free. Thus the tables used here in the four classes positive, negative, blind, bright are the same at all ranks. In particular the common blind counts are 3,2,5 for products of absolute value 1,2,4.
* Use the **actual root signs** argument of the [heavy-arm proof](../2026-12-31-fano-heavy-neighbor-eight/), not its degree bound. Two arms oriented to have product +4 with a center have positive mutual product exactly when their contact squares meet. For intersecting squares this is alignment at the shared site. For disjoint squares, product +2 is impossible: one of the two common adjacent sites would be bright for the center and would need two different opposite-sign neighbors of that center on the same shore. At absolute one, each square contains a site blind for the other arm; the two sites have opposite signs. The arm sites blind for the other arm have the same sign as the unique shared point on that arm. Thus the product is negative.
* To see the last square assertion, take the binary Fano labeling with cross adjacency given by dot product one. A square with positive labels a,b and negative labels c,d has private blind roots a XOR b and c XOR d on the respective shores. Among the 210 pairs of distinct squares, 84 are disjoint, 42 meet in one site and 84 in an edge. At one common site the two private hits have its sign; at an edge both hits are absent. The program checks all three statements. Two arms cannot use the identical square, since a weak pair has at most two common sites.

## Audit of the finite tests

Follow the signed [square generator](../2026-12-31-fano-global-no-k24/) and [physical board equations](../2026-12-31-fano-global-no-k23/) with **two** arms. Normalize f,k to positive product. The shared site or shared edge is fixed by the binary coordinate choice. For each arm orient toward f. Its two contact squares intersect precisely in the shared sites that are in that arm. The preceding sign rule determines its orientation toward k. The private hits determine the blind-root colors in the two squares. The two count cutoffs in `sub` (at most two or four squares through shared sites, and at most two using one edge) hold automatically for two squares. In particular **the two squares may share an edge**. No edge-disjointness theorem is used. When two known common arm sites are present, they must be adjacent; no root blind for the other end can be adjacent to a root of that end.

All remaining steps are intrinsic to the 99-site graph. A root has four opposite neighbors and ten bright neighbors. A blind site has fourteen bright neighbors; a bright site has one root neighbor of each sign and three blind neighbors. Within the two end supports the remaining edges therefore consist of four matchings between exclusive bright roots of prescribed signs. Enumerate all such matchings consistent with graph codegrees and class counts; identify only by relabeling. For each new site enumerate its mask on the known supports and its four classes. The two end masks must agree on the intersection and all common-neighbor capacities must hold. In particular a common neighbor of two same-shore roots is necessarily an opposite root, since the two common neighbors are already present in that Fano design. These tests use the degree, codegree, and signed class tables, not any finite-field rank. Nonnegative multiplicities must meet the residual degree, codegree and class equations of the cited proofs.

For 11 and 12 the [weak-diagonal verifier](../2026-12-31-fano-four-cycles-weak-diagonal/) contradicts these equations directly by zero or contained supports or integer certificates. For 22 the first diagonal test reduces 1,192 boards to 65. The second diagonal must itself be one of the same 65. Apply the [two-diagonal union test](../2026-12-31-fano-no-four-cycle/): identify all shared sites by their four signed classes and full induced graph, try every compatible neighborhood on each remaining site of the union, and require consistent adjacencies and available common-neighbor slots. For each completed union the residual multiplicity equations have conflicting equal supports. The omissions in the sanitized replay are other theorems' entry points and an optimizer used only for discovery; no candidate filter or certificate data has been changed.

| Absolute diagonal products | Labelled boards | Representatives | Exterior columns in first test | Integer price terms | First-test survivors |
|:--:|--:|--:|--:|--:|--:|
| 1,1 | 1,072 | 543 | 451,529 | 848 | 0 |
| 1,2 | 2,146 | 596 | 491,671 | 650 | 0 |
| 2,2 | 6,796 | 1,192 | 956,769 | 50,920 | 65 |

The 22 union test has 2,218 alignments, 224 completed unions and 198,831 exterior columns at the last test. None survives. These are counts of intermediate labeled tests, not isomorphism classes of whole graphs.

## Reproduction

Run `python3 -IBu verify.py` from this folder in the full progress checkout, or pass the progress directory as the single argument. Only the Python standard library is needed. Twelve source and certificate files in the four named sibling packages are checked by SHA-256. Edits are made only in temporary copies, with the three import digests updated to the hashes of the reduced sources. The final legacy log for the 22 test retains its original rank-38 wording. The rank-free conclusion is the deduction above.
