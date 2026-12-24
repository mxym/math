# Two Fanos with three cubic components: the six-dimensional 11-pole is nondegenerate on physical rows

Zhang, Yongxian

In the three-component case of two eligible Fanos in one determinant-49 extension, the matrix of actual site traces on the six harmonic coordinates at prime 11 has zero kernel. Consequently the pole has rank **six** rather than merely at least four. After removing centered hosts and all unoccupied corners there are still at least six real dimensions. Thus \(M\le8+j\le12\), where \(M\) counts the four endpoint hosts too and \(j\le4\) counts occupied corners. This conclusion has no residual-rank or marker-support restriction. It does **not** exclude the three-component case itself.

### The 24 signed sites: an unconditional physical core

By the [opposite-corner matching theorem](https://github.com/mxym/math/commit/aa45aee59cbaf0e8d6159137510a91d78341b64e), within the four common sign sites the opposite pairs are adjacent and the other pairs are not. Within each Fano use the usual seven nonzero binary 3-vectors for points and lines, with adjacency \(p\cdot n=1\). Its two selected points have independent coordinates. Each of the two selected lines contains exactly its named matching point in the incidence plane (i.e. one of the two is a graph nonneighbor); their intersection is outside the line through the two selected points. This gives a basis and identifies the whole ordered quadruple up to a linear relabeling. Accordingly the code uses ordered point labels \(1,2\) and ordered line labels \(2,1\), consistent with the graph matching. The choices on the two Fanos extend to independent relabelings of their ten exclusive sites.

It remains to specify the edges joining exclusive sites of the two different Fanos. Each exclusive has exactly one neighbor in each signed shore of the other Fano. In each pair of five-site groups, three of the five sites on either side have their neighbor already at a corner (one of the opposite-sign corner's four neighbors is its matched opposite corner). The remaining two on each side require a perfect matching. This gives \(2^4=16\) named candidate cores. Apply the graph condition \(|N_C(u)\cap N_C(v)|\le 2-A_{uv}\) within the 24 sites. It excludes 15 candidates and leaves the uniquely specified mask 15. This part does not use the cubic component count.

### All possible nonzero harmonic modes

Now let the three components be \(K_{5,5}\setminus C_{10}\). Use the [physical pole formula and isotropy proof](https://github.com/mxym/math/commit/5f443bef2c1787ebe77501c57b7fcacddd09d96a): if \(k=\dim\ker\Phi\) then the full pole rank is \(6-2k\). Suppose a nonzero \(z\in\ker\Phi\) exists. Set \(\omega=3\) mod 11. In one component give the left \(i\) value \(x\omega^i+y\omega^{-i}\) and the right \(i\) value \(2x\omega^i+6y\omega^{-i}\), with left \(i\) missing right \(i,i+1\). This is the same pair of mode coordinates as the preceding formula: take right coefficients \(2x,6y\) so that the left coefficients become \(x,y\) modulo 11. The isotropy equation is \(\sum_c x_cy_c=0\).

Independently rotate/reflect the three pentagons (rotations rescale the two coefficients reciprocally; reflection exchanges them), permute components, and scale the entire mode by a nonzero scalar. These operations preserve both named shores and give 15 representatives of nonzero isotropic triples. On either shore each sign group gives a perfect matching of five triples, one site per component, each of value sum zero in the mode. Exhaustively trying the two permutations per side leaves six representatives, in the order printed by the checker.

For representatives 0 and 4, enumerate all possible outside traces on the 30 cubic sites: a three-site exclusive trace, one on each component of a single shore, or a six-site remote trace. The latter is mixed in all components or has one each of double-left, mixed, double-right. A double is a distance-two pair; closer pairs already have two common neighbors in the component. Keep only traces whose mode sum vanishes. In the resulting 1,875 and 2,467 columns, every vertex of the cubic needs 11 incidences outside the cubic, and every distinct pair \((u,v)\) needs \(2-A_{uv}-|N_W(u)\cap N_W(v)|\). The embedded integer price for these 465 equations is nonnegative on every allowed column but gives respectively \(-9918,-7455\) on the required vector. Hence neither mode is possible.

### The remaining four representatives require too many real dimensions

Remove from the real minus-four eigenspace the \(28=31-3\) independent W-stations, the two perpendicular Fano fields, and the four independent corner projections. The latter have Gram \(2I_4\) after the preceding projections. The remaining space has dimension **10**, with no assumption whatsoever about nonendpoint hosts.

Here is its exact Gram on the 20 exclusive labels. Put \(T=(1_{x\sim w})\) on those labels against the 30 W-sites, let \(L^+\) be the direct sum of the three ten-site ordinary Laplacian pseudoinverses, let \(R\) be the matrix of both Fano signs on the labels and \(R_c\) their rows on the corners. With \(A_S,A_{cS}\) from the unique core, write
\[
 B=J/10-A_{cS}-R_cR^t/2,\qquad
 G=K-TL^+T^t,\quad
 K=3I-A_S+11J/100-RR^t/2-B^t B/2 .
\]
Indeed the W-uniform subtraction is \(1/900\) on two exclusive sites, \(1/90\) on an exclusive and a corner, and \(1/9\) on two corners: the W-entry sums are respectively \(1/3\) and \(10/3\), and their product is divided by 100. Corners have no W-neighbors, so their nonconstant W contribution vanishes. This yields exactly the displayed entries starting from \(7P=3I-A+J/9\). The block pseudoinverse is \((L+J/10)^{-1}-J/10\), and \(3300G\) is integral.

For the first two sign groups (one Fano), take every ordered pair of their permitted five-triple matchings. They must have no common triple, since three common neighbors are impossible. Independently assign each matching bijectively to the five physical sites of its group. Discard only choices in which two sites of opposite sign already exceed the common-neighbor allowance from the 24-core and the W-sites. Choose the first four named sites of each of the two groups as eight anchor rows. For each matching for the third group, try all 120 injections of its first four named sites into its five slots. When the eight-anchor Gram is invertible mod 10007, its Schur complement on these four further sites must have rank at most two mod 10007: the full real Gram rank is at most ten and reduction of the integral matrix cannot increase rank. For every injection, some principal three-row determinant is nonzero. The counts are:

| representative | admissible assignments on first two groups | singular eight-anchor matrices mod 10007 | surviving regular assignments |
|---|---:|---:|---:|
| 1 | 15,120 | 0 | 0 |
| 2 | 5,040 | 40 | 0 |
| 3 | 7,104 | 0 | 0 |
| 5 | 15,120 | 40 | 0 |

For each of the 80 modular-singular cases an *exact rational* null relation of the eight-anchor Gram exists. In a positive semidefinite real Gram this is a zero linear combination of the actual station vectors. Thus its products with all five third-group vectors vanish. Equivalently the five named \(K\)-products with the null relation must be a permutation of the five slot \(TL^+T^t\)-products. No admissible third-group matching passes this exact multiset equality. This handles the singular cases without relying on whether a modular null vector lifts.

All six alternatives now contradict necessary physical conditions. Hence \(k=0\), giving pole rank 6. Subtraction of hosts has denominators prime to 11, and [unoccupied orthogonal corners](https://github.com/mxym/math/commit/a0cc0458047db0bbdc0be1f0b8a0a3cbd1e12188) preserve the pole as well. The host span has rank \(M-4\) by the [global exclusion of C5](https://github.com/mxym/math/commit/9855c0444ce094394d7b90552277476fba0181f8). Adding the \(4-j\) unused corners and the six missing dimensions in the 14-space gives \((M-4)+(4-j)+6\le14\), as claimed.

Run `OPENBLAS_NUM_THREADS=1 python -I six-pole.py` with NumPy available. The verifier uses exact rational elimination for the ten-site inverse and physical zero relations, Python integer prices, and bounded signed 64-bit integer arithmetic for the modular batches; no floating point or numerical rank test is used.
