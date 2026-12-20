# Three zero-residual far-word orbits excluded on a connected, doubly aligned shell

Zhang, Yongxian · 2026-12-20

This is conditional on rank 38 over F7, on one endpoint lift of [axis shape 396](2026-12-20-rank38-double-alignment.md), and then on the displayed exterior contact word. It excludes 72 labelled contact words, not the endpoint lift or shape itself. No automorphism of the hypothetical 99-graph is assumed.

Take the root triangle 0,1,2 and three sets of twelve wing points 3–14,15–26,27–38. Within each wing consecutive bits of an axis are mates. The first two cross-wing transfers are identity and the last transfer has zero-based sequence (2,4,6,8,9,7,0,10,11,1,5,3). This realizes axis table ((1,2),(3,4),(3,4),(0,5),(0,5),(1,2)); the 4096 labelled endpoint lifts have seven orbits under simultaneous axis permutations preserving the table and endpoint flips. The selected lift is in a 128-element orbit. Its 39-point principal Gram M=3I−H+4J has rank 36 and discriminant 4 modulo 7. The ambient rank-38 Gram has square discriminant, by the established rank-38 discriminant criterion; its complementary plane to this nondegenerate 36-space is therefore isometric to diag(1,1). It is anisotropic over F7, since −1 is a nonsquare. The three closed root relations (A+4I)e_i for i=0,1,2 vanish in the full marking quotient, so the near labels indeed span only the 36-dimensional principal space.

Each exterior station touches precisely two nonmate points in each wing. Enumerate all 60³ such six-element words. Delete any individual that exceeds the common-neighbor budget, or whose old block augmented by it violates either real positive semidefinite matrix 27I−9A+J or 44I+11A−2J. This leaves 69,432. Let P be principal pivots on the old Gram, u_y=(4−v_y)|P the known Gram row, and D=M[P,P]⁻¹. For 9,156 words the needed residual norm −u_y D u_yᵀ vanishes. The residual vector is then zero. The full root-triangle-preserving labelled automorphism group of the old graph (24 verified permutations) has 386 orbits on those 9,156 words: 377 of size 24 and 9 of size 12. Any relabelling is merely an equivalence of partial inputs.

Fix one such x. For every other full word z, the adjacency value is forced to e=4−u_z D u_xᵀ mod 7; delete unless e is literally 0 or 1. Apply the ordinary old pair residue, old-to-new common-neighbor budgets, and both real PSD two-row constraints to the old graph with x,z added. No pair of other far stations is assigned an edge. Setting a nonnegative count for every surviving (z,e), necessary linear equations are:
* For each distinct pair i,j of the 36 wing points, their accumulated co-incidence is K_ij−v_x[i]v_x[j], where K=12I+2J−H−H².
* For each wing point j, among x-adjacent station rows its incidence is 2−v_x[j]−(Hv_x)[j].
The six-letter words already enforce the weight and color counts. The equations are relaxed over nonnegative rationals.

The attached verifier explicitly recomputes every candidate column, checks pointwise nonnegative scalar products with the provided integer dual, and verifies its strictly negative scalar product with the right-hand side. The three rows below are nonequivalent under the 24 verified symmetries; each orbit has size 24.

|x (physical labels)|remaining columns|integer contradiction|
|---|---:|---:|
|3,5,15,19,29,37|6,455|−8,606,020|
|3,5,15,19,30,36|3,123|−995,306|
|3,5,15,19,31,38|1,495|−1,536,051|

**Exact positive control:** for the first x, drop only the finite-rank adjacency requirement; permit e=0 and/or 1 as governed by the same ordinary and real two-station gates. The enclosed 541 positive integer numerators over one positive 398-bit denominator satisfy every marginal equation exactly. This is a fractional solution to the pre-rank relaxation, not a physical completion. No floating-point optimization is used in the verifier. Run `OPENBLAS_NUM_THREADS=1 python3 2026-12-20-rank38-396-null-far-word.py` (Python 3 and NumPy only).
