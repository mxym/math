# A one-mark three-dimensional test for rank 38: complete exclusions of endpoints 2_1 and 3_0

Research: Zhang, Yongxian.

Use the [connected doubly aligned 39-site chart](../2026-12-20-rank38-double-aligned-endpoint-30-21/README.md), with within-shore mates `i xor 1`, identity links `P_i Q_i` and `Q_i R_i`, and final links `R_i P_pi(i)`. All site indices below include the first three roots (numbered 0, 1, 2). We exclude exactly the specified nonsaturated physical shell inputs under total rank 38; no assertion is made about all principal-rank-35 shells.

|Input|Final permutation pi, zero-based|det(old regular block), mod 7|Hidden-ray bank|Center|First × second caps|Complete stars|
|--|--|--:|--:|--:|--:|--:|
|2_1|2,3,4,5,6,8,1,9,10,11,0,7|5|9,308|8|730 × 787 = 574,510|0|
|3_0|2,3,4,5,6,8,0,10,1,11,7,9|6|9,910|7|789 × 878 = 692,742|0|

**Why there is a named true isotropic mark.** Use `G=3I−A+4J` over F7, of total rank 38 and square discriminant. In a nondegenerate 38-dimensional Gram model, the principal old rank is 35. The harmonic space of the old 36 near sites, with all three shore sums zero, is one-dimensional. Let h be the displayed generator, extended by zero at the roots. It is in the old principal kernel. If its label were zero in the full 38-space, each of the 60 six-contact words w would have `sum_{i in w} h_i=0 mod 7`. The checker first lists the legal physical words with this property. It verifies the integer nonnegative price `binom((sum_{i in w} K_i−b)/7,2)` on all of them, but the required sum from the exact unary and pair marginals equals **−1** for each input. Thus the label of h is nonzero and is orthogonal to the old span, including itself. The bank and negative cost only prove this visibility, not the final shell exclusion.

Split off a regular old block. Its orthogonal complement is a nondegenerate ternary space over F7; normalize the nonzero mark to (0,0,1). A hyperbolic partner and its one-dimensional perpendicular give
```
q(a,t,b) = 2ab + gamma t²,     gamma = −det(old regular block) mod 7.
```
Indeed the ternary determinant class is the reciprocal of the old determinant (the same square class); the hyperbolic plane has determinant −1. The fixed mark pairing at a far word is `a=−sum_{i in w}h_i`. Its residual norm and all old-block residual pairings are determined by Schur subtraction; no putative norm-14 obstruction or extra integrality assumption is used. At zero mark pairing the possible norms are exactly `gamma t²`, including zero. The generator discards only physically impossible contact words, impossible real residual norms, and impossible mod-7 norms.

The transformations
```
(a,t,b) → (a, e t + k a, b − gamma (e k t + k² a/2))
   e in {−1,+1}, k in F7
```
are explicitly norm preserving, comprise a group of order 14, and fix the ordered mark. Enumerate every one of 343 first vectors modulo that group and every one of 343 second vectors modulo the stabilizer of the first. This produces 9,625 ordered pair charts before splitting by the two fixed pairings, norms and mutual Gram entry. Degenerate caps are kept. This coordinate reduction is not an automorphism assumption on any graph. In these receipts the old graph is not used to identify *any* two first physical caps either.

At the selected old site, two previously unfilled transverse edges need (different) capping far neighbors, which are not adjacent to each other. The other eight far neighbors must form four disjoint adjacent pairs. For each ordered cap-word pair, and each vector chart of their required norms, pairings and mutual inner product, test all compatible tail words and **all** residual vectors of each word. Require all old unary/common-neighbor quotas, exact pairing patterns between all ten far vectors, physical adjacency bounds and the two outward-rounded real principal-block tests as in the [previous four-dimensional replay](../2026-12-20-rank38-double-aligned-endpoint-26-28/README.md). In total 1,267,252 physical cap pairs were tested, no claimed row used a cutoff and none admitted a ten-neighbor star. These are necessary tests, so they suffice for the stated exclusions.

## Reproduce

```sh
set -o pipefail
for k in 2_1 3_0; do
  python3 check.py "input-$k.json"
  python3 generate.py "input-$k.json" | node --expose-gc star.js > "live-$k.txt"
  python3 check.py "input-$k.json" "live-$k.txt"
done
node --expose-gc star.js < positive.json
```

The checker is standard-library Python; full regeneration also needs NumPy and Node. Each compressed receipt includes every first cap, its physical index and norm, and all second caps subdivided by the first unsuccessful stage. A live run is compared row by row. The deliberately solvable ten-word positive control must print `LOOSE49 0 1 2,6,3,7,4,8,5,9`; it exercises the intact search, but is not itself a partial Conway graph.