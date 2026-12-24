# An unrooted angle-ten pair of norm-18 fields must have crossing size 11 or 12

Zhang, Yongxian

Let x,y be signed-unit integral neutral fields of squared norm 18 in an SRG(99,14,1,2), oriented so that x·y=−10. Then q=x+y is a true norm-16 field. Splitting the positive and negative shores of q according to x and y as in §1, the number of edges between the two x-parts of the shores must be **11 or 12**. There is no specified slot, marked root, rank, or shell-absence assumption. This does not exclude angle ten altogether.

## 1. Complete core

Use the [rank-free 016 support](../2026-12-20-rank-free-44/README.md), [height-two independence](../2026-12-20-independent-height-two/README.md), and [018 height-three rules](../../unpublished-neighbor-sieve/shared-norm-18/height-three.md). In either field each shore is independent; each support point has four opposite-shore contacts. A zero has equal contact counts on either shore (its height). For 016, the eight height-two sites are independent; the other heights are 64 ones and 11 zeros. For 018, only one site at most has height three, none has greater height, its six support contacts induce a perfect matching and its other neighbours all have height at most one. The earlier [rooted result](../2026-12-23-unrestricted-018-018-diff016-slots/README.md) treats a common positive slot and does *not* cover arbitrary pairs.

Use the actual eight 016 column masks 53,77,83,106,154,166,169,212. On its positive shore let A,A' belong to x,y; on its negative shore let B,B' belong to x,y. Elsewhere x and y cancel on ten private sites C,D, where x is positive, negative, respectively. Thus x has shores A+C and B+D, while y has shores A'+D and B'+C. Write a=|A|, b=|B|. Then a+b=8, |C|=9−a, |D|=9−b. A private C site touches only A',B,D in this core, with h neighbours in each of A',B and 4−h in D, where h≤2. Interchange C,D and A',B with A,B' for the other side. Both private shores have size at least four: if, e.g., |D|≤3 then ≥7 members of C each use at least one pair in D, whose total capacity is at most 2 binom(3,2)=6. Thus all a,b=3,4,5 are included (up to exchanging x,y take a≤b).

The crossing size e=e(A,B)=e(A',B') by degree four and a+b=8. The C and D height sums are 4b−e and 4a−e. We do not require any blind site or forbid a zero remaining contact count. Enumerate all A,B, reducing by verified shore-preserving permutations; on C,D list every sorted multiset of balanced height≤2 contact masks that meets all 16 support row degrees. Complete the remaining C–D binary matrix with degrees 4−h and use only the bound on common neighbours, 2−[adjacent]. All completed cases have a=b=4 and five sites in each private class. The totals before and after the final signed core isomorphisms are:

| e | 9 | 10 | 11 | 12 |
|--:|--:|--:|--:|--:|
| listed |219|7982|29420|41472|
| distinct representatives |73|1952|7653|2814|

For the final quotient test all 16 actual shore-preserving or reversing relabellings of the 016 matrix, and interchange x,y. First minimize the transported A,B mask. Sort the C masks, trying all orders within tied classes, and sort the D rows by their 016 mask and full C-neighbour bit pattern. This materializes the entire labelled core; no hash collisions or unverified orbit sizes enter the quotient.

## 2. Exact extension

All remaining sites are zeros in q,x,y. Given core adjacency X, list all allowable neighbour masks m. Each must have balanced counts in each of the three fields, satisfy the height-three and height-two restrictions, meet the SRG codegrees against every core vertex, and not spend a saturated core-pair quota. If a completion exists then nonnegative integer multiplicities satisfy

* total 99−|X|; vertex rows 14−degree; pair rows 2−[adjacent]−|common core neighbours|;
* exactly the outstanding eight height-two sites of q; at most the remaining allowance of one height-three site in each of x,y.

Replace a variable's bounds by their tight implications from these individual exact or upper rows, using integer bounds. Eliminate its fixed lower count and check the binary column span of the exact rows. A supplied integer separator has nonnegative coefficients on upper rows, nonnegative value on every remaining column, and strictly negative value on the actual residual right side. At unresolved nodes, a positive lower count forces that particular next neighbour mask as an actual vertex; otherwise an unsatisfied exact row of positive count forces at least one of its surviving masks. Each child adds a new *physical* site with all its adjacencies to the current core fixed; enumerate and test anew. The checker recalculates the branch and requires every child.

Four exceptional e=10 cores use the full q support to branch by signatures. On each eight-shore exactly eight pairs have one remaining common neighbour (after its negative or positive shore); these are exactly the contact pairs of the eight physical height-two vertices, each used once. Match the two sets of eight pairs in all 8! orders. Each four-neighbour word on the sixteen sites induces maximum degree one (a vertex neighbourhood is a matching). For each positive/negative support pair i,j the number of height-one sites of that signature is exactly 2−[i∼j] minus the number of height-two words containing both. Nonnegativity and the local matching test leave 1,820 possible assignments before a particular decomposition is chosen. No symmetry quotient is used here.

For each assignment, the eight height-two signatures occur once each, the 64 one-by-one signatures have their prescribed multiplicities, and eleven sites have signature zero. Subtract the already specified private vertices and each later actual vertex of the branch. Keep every assignment not directly refuted by negative demand or insufficient column capacity. The latter is computed using an upper bound of one for a mask containing at least three core sites (otherwise two distinct copies would share ≥3 neighbours), and the actual residual row requirements. The augmented exact rows can now be used in the same integer replay. For representatives 1853,9646,9648,9649 there are respectively 35,29,29,29 surviving initial assignments; every one is contradicted. These are numbers of necessary branches, not counts of graphs.

Run `python3 -B verify.py` with Python 3.10+ and Node.js 18+ in this directory. No numeric package, solver, precomputed graph catalogue or remote fetch is used. The compressed tables contain only integer certificates and explicit branch children. The verifier regenerates all 79,093 initial cores and checks all 2,025 low representatives. The 10,467 representatives at e=11,12 are **not** declared excluded here.

Exact end-to-end replay: 2,213 nodes = 467 local conflicts + 1,416 integer-bound conflicts + 273 strict integer separators + 57 branching nodes.


Independent cold replay `python3 -B verify.py` reproduced all four actual height-two matching counts (35,29,29,29) and the complete 2,025 canonical low-crossing core exclusions: 2,213 nodes (467 local, 1,416 integer conflicts, 273 strict prices, 57 branches); exit 0.
