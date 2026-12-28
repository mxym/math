# Four complete rectangles on a four-prism doubly centered edge are impossible; the S=5 layer closes

Zhang, Yongxian

**Local theorem.** Fix a triangle T of a Conway (99,14,1,2) candidate and an edge e in T which carries two independent genuine centered 121 directions. Suppose rank over F7 of K=27I+J−9A is at most 38. If exactly four triangular prisms have e as a longitudinal edge, their four indicated vertex triples cannot all complete to genuine 3×3 rook grids through T. This local theorem requires no assumption on other prisms, the ambient palette, or any ordinary 016 incidence. It is a theorem about exactly four physical wing four-cycles. In particular, **it does not assert impossibility of four completed among six such prisms**.

**Global corollary.** The entire S=5 stratum of the two remaining fourth-entry rank-38 supports (with or without genuine 228) is impossible. Here S counts native 123 axes in the existing global inventory. This is not a contradiction for S=0,…,4; the full fourth branch and the Conway 99 existence problem are not solved by this note.

## Why the corollary follows

* At S=5, the [saturated-grid theorem and original-221 price](https://github.com/mxym/math/commit/ee09c419) force every physical triangular prism to complete, and g121≥2770. A physical edge carries at most four directed 121 fields, at most two if it has fewer than two centered directions. Out of 693 edges at most one can be deficient, since 4×693=2772. Every triangle therefore contains a doubly centered edge.
* The [independent five-price global calculation](https://github.com/mxym/math/commit/5b21a235864fcea1bce54e28f1cfc620ce330585) allows only G=62 or G=63 grids and forces at least 14 or 18 triangles respectively through at least four grids. Pick one such triangle T and any of its doubly centered edges e.
* Its two twelve-tip wings have b alternating four-cycles, one per physical prism with e longitudinal. Each such prism completes uniquely, by the unique common neighbor on each longitudinal edge, and each genuine grid on T contains exactly one such prism for this e. Thus b=d(T)≥4. The two signed wing-quadrant pairs each contain twelve tips; their alternating cycles have lengths 4,8,12, so each contributes 0,1 or 3 four-cycles. Hence b≤6 and b≠5. If b=4 all four complete, contrary to the local theorem below. If b=6 all six complete, contrary to the [six-grid theorem](https://github.com/mxym/math/commit/5cf8126d1237d4626281d1f4c63015fa9b8f6ce6). Both possibilities fail.

## The local finite proof

This proof uses the [same 39-site catalogue, grid-closure and exterior-column lemmas as the six-grid certificate](../2026-12-28-rank38-double121-six-grids). Here exactly four wing four-cycles are detected on 121,273 canonical panels, not six on 52,583. For each of the four cycles independently, its pair of missing wing sites attached to the cap have fixed neighbors in both old wings. The two dark sites missed in each marked hexagon are of opposite sign and must go together to the same new cap-site. This leaves exactly four choices per cycle, not an arbitrary truncation of the third wing. Enumerate all 4⁴ assignments, retaining every physically and mod-7-rank compatible board. This gives 1,111,173 marked extensions on 47 vertices. The four unused tip labels on each wing and the not-yet-named outside vertices remain possible: no sixth-grid completion or assertion about another prism is imposed.

There are 52 exterior vertices per board. Exactly eight singleton U and V signatures are already paid by the grid caps. For each other old signature enumerate the remaining dark masks and the new eight-bit projection, with exactly one neighbor in each true grid, including the case of an as yet unplaced cap-neighbor. Test old pair capacities, positive-semidefinite necessary bounds by explicit integer quadratic form, and mod-7 rank on the **literal** 47-vertex Gram and its one-column extensions. Then require that the U and V signatures and every old degree/codegree have sufficient different permitted masks. The complete separation census, grouped by the 47-site chart's **mod-7** rank and first failure, is:

| mod-7 rank of the 47-site Gram | missing wing signature | missing degree/codegree | remaining |
|---:|---:|---:|---:|
|38|1,084,278|0|0|
|37|26,478|0|0|
|36|40|148|211|
|35|0|4|14|

On the 225 remaining literal boards, 116 violate an exact global-projector condition on the whole 47-site panel. For clarity the two real positive semidefinite matrices are K and 44I−2J+11A, of ranks 44 and 54. The verifier performs arbitrary-precision fraction-free symmetric elimination, including a zero-diagonal/nonzero-off-diagonal test; it never treats a numerical tolerance as a negative eigenvalue. For each of the other 109 boards regenerate every exterior candidate and apply the exact diagonal Schur bound of each projector on an independent principal minor. Every mask retained receives a nonnegative integer coefficient under its stored dual, while total exterior count (52), all old residual degrees and all old residual codegrees give a strictly negative right-hand side. The mask totals and minimum gap are printed by the independent replay. Terminal certificates are paired with the *complete* literal labeled 47-site identifier rather than relying on a truncated hash. The compressed price bundle is checked by SHA-256; no optimization solver is needed for verification.

Run `python3 -IBu verify.py --jobs 3` in the repository, with Python 3.10+ and a GNU-compatible C++17 compiler. For individually downloaded copies, additionally use `--base PATH --projector PATH --grid PATH` for the sibling directories named in verify.py (commits 75fc92a9, f9a88ecb, and 5cf8126d). One worker suffices; the jobs parameter merely partitions the full four-cycle census without omissions or overlaps. A few hundred MiB of temporary space and several minutes of CPU time may be needed.

Independent full replay: 369,103 + 371,452 + 370,618 marked extensions; 48 + 85 + 92 surviving boards; total 48,975 final exterior mask columns, strict gap at least 814. All checks passed.
