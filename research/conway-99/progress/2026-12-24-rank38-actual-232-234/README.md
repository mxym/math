# Exact rank-38 charge-two unit populations at 32 and 34

Zhang, Yongxian

Let G2s count all physical fields of one signed charge +2 and cost s in the actual graph, and U2s just the unit-coordinate ones. The conjugate charge −2 in the unreduced atlas is in bijection by sign reversal; the populations here are **not doubled**. This provides a finite 138-coordinate supply for the [actual 026 angle-7 receipt](https://github.com/mxym/math/commit/f2c29a0cb8a81e8795d18002eee0a9de44ef2ea6); it does not itself exclude the graph.

Fix s=32 or 34. In the atlas let w_−,w₀,w₊ be the three site-averaged single signed rows `nonneg('W', (-2,s,i))` with i=−1,0,+1. Every coordinate t is at most 2 in absolute value. Indeed, d_i=(3I−A)e_i has cost 23, charge 1 and dot product 7t−4 with this charge−2 field b. For t≥3 the charge−3 field b−d_i would have cost s+31−14t≤23<33; for t≤−3 the charge−1 field b+d_i would have cost s+15+14t≤7<11. Both contradict |Σb_i|=11|charge|≤Σb_i² for integral fields. The same site translation holds in the raw extension census. Summing 4−t² over the 99 stations therefore gives the extension-averaged mass
`W2s=99(3w_−+4w₀+3w₊)/(396−s)`.
Both centered residues 9s−44 are nonzero mod 7. The [original site-count theorem](https://github.com/mxym/math/blob/7be566da126de6f3432f16899debbcd02a598a21/research/conway-99/unpublished-neighbor-sieve/shared-norm-18/original-site-populations.md) gives the graph-wide raw mass G2s=344W2s. Direct exact calibration against all four existing named W2s at 22,26,28,30 and each anisotropic named G2s is included.

In fact the former safe raw subtractions are exact:
```
U232 = G232 − G335
U234 = G234 − 16 G121 − 2 G337.
```
For a charge +2 field b with b_i=+2, b−d_i has charge 1 and cost s−13. This is impossible at s=32 (cost19); at s=34 it is a unit 121 with value −1 at i. The converse takes each of the sixteen negative stations of a true 121, and the resulting field has unique +2. If b_i=−2, b+d_i has charge 3 and cost s+3, with +1 at i. At costs 35,37 all raw fields are unit, with respectively one and two positive stations. Conversely each such station gives b with unique −2; when there are two positive stations they are nonadjacent, so its 337 inverse has no +2. These signed-unit facts and inverse uniqueness are the [short-charge station proof and two disjoint lifts](https://github.com/mxym/math/commit/7dc91089f1d446b3bb7a95de65f196c10f335323). Since ±2 exhaust all possible nonunit coordinates, the subtractions account for *all* nonunits. This is special to these two costs.

Thus if G337=0, the number of unoriented 026 angle-7 pairs using the physical 234 supply of f2c29a0c is at most 9(G234−16G121) at rank 38, with a *single* one-sign copy of the unit field inventory. Source and receipt normalization must be retained if charging subsets. Reproduce: `python -I verify.py atlas.json.gz` against the original native atlas with the SHA256 asserted in the script.