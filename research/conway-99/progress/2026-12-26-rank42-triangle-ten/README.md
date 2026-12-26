# The only actual graph triangles still eligible for eleven splittings are six-grid triangles

Zhang, Yongxian

On the rank-42 determinant-49 no-Fano N412, (M,S)=(0,1) face, let p_C count unordered pairs of true equitable 333 marks meeting in the physical graph triangle C and let g_C count actual grids with line C. Then **p_C ≤10 on every triangle with g_C≠6**. At six grids we only assert the previous p_C≤11. There are at most three such lines without rank or symmetry assumptions, by the [six-prism root theorem](../2026-12-20-six-prism-roots-at-most-three.md). Consequently
```
 Σ_C p_C ≤ 2310 + n6 ≤2313,       C8+J3 ≤ 795·41 + 2313 = 34908.
```
The sum is over the graph’s 231 triangles. For the final mixed-plus-pure inventory use the same prices and scope as in the [eleven theorem](../2026-12-25-rank42-actual-triangle-eleven/README.md); the earlier numerical bound for this combined inventory was 35136. No occurrence, full selected-face exclusion, rank exclusion or solution of the graph problem is claimed. The earlier whole-graph bound for actual grids is [G≤63](../../../theory-2026-12-13/conway-99/grid-bound-63/README.md); the new 2313 does **not** depend on improving it.

[Two prisms](two-grid.md) excludes eleven at g≤2 by exact pair-frequency transport and sign moments; [three prisms](three-grid.md) excludes eleven at g=3 by a complete 18-site wing template test. Five prisms are impossible: the remaining six sites would be a sixth prism. Below we close the four-prism case. All computations are rational or integer. Each constituent theorem fixes the same actual centered splitting Gram, not interchangeable abstract mark sets.

## The one-dimensional missing direction at four prisms

The cubic wing consists of four prisms and one connected twelve-block B. The space of actual −4 fields zero on the triangle and its wing has dimension 12. Its geometric projector Π has on R the physical diagonal d from the [local energy formula](two-grid.md). For eleven true independent H sign columns, their projector has diagonal v=(11−yᵀMy)/56 for an allowed sum y of the row signs in the four sectors n, where M=(14I+K diag(n))⁻¹K. This is **not** assumed to equal d. The difference of the two projectors is rational, positive semidefinite, rank one and has trace one. Consequently all its nonzero diagonals δ=d−v are positive rationals of one common square class, and δ=0 is allowed in every class. Indeed two nonzero diagonal entries in a rational rank-one positive matrix have square product by the two-by-two minors. Conversely this is only a necessary filter.

Generate the 35 named-wing twelve-block representatives and their 15 exact histograms of physical d, as in the [old twelve-splitting analysis](../2026-12-25-rank42-actual-triangle-eleven/README.md) or two-grid proof. For all 364 labelled n of sum eleven, for each histogram and each positive square class represented at some bin, require a nonnegative δ of this class or zero at *every* bin. The sign sums may be taken modulo simultaneous negation for these diagonal tests. There are 36 class/board/population triples after this filter. Each bin multiplicity is its required number of physical sites; summing its minimum or maximum allowed δ over all bins must enclose one. This leaves 16. Likewise enclose each true component moment Σ y_i y_j=4(14[i=j]n_i+K_ij n_i n_j), including diagonal and off-diagonal; eight remain. Every one has square class 35 and population one of (0,4,3,4), (3,4,0,4), (4,0,4,3), (4,3,4,0). There are two surviving histograms per population.

### First histogram: a ten-entry separating vector

The three bin values and multiplicities are (4/21,24), (43/210,24), (22/105,12). Each of its 22 candidate sign/defect rows gives a column consisting of the three one-hot bins, the six pair moments y_i y_j on its three nonempty sectors in lexicographic order i≤j, and the last entry 1260δ. The required sum is the three bin multiplicities, the six exact moments above and 1260. For the four n in the displayed order separating vectors are:
```
141 51 141   -7 36 -19 -33 36 -7  -2
141 51 141  -33 36 -36  -7 19 -7  -2
141 51 141   -7 19 -36  -7 36 -33 -2
141 51 141   -7 36 -19 -33 36 -7  -2
```
All candidate column dot products are nonnegative, while the required vector has dot product −72 in all four cases.

### Second histogram: an incompatible pair of actual remote sites

Here the five (d,multiplicity) are (67/420,12), (64/315,12), (22/105,24), (13/60,6), (277/1260,6). Exactly one of the 35 named twelve-block representatives has this histogram; the code checks this before using the labels. In that block choose footprints f={0,4}, l={0,3}, of positive pair quota and diagonals 67/420 and 277/1260. Two distinct actual remote sites r,s must therefore realize these two different footprints.

The geometric off-diagonal, with e=[r∼s], is
```
 7Π_rs = 1/12−e−1_fᵀ L_B^+ 1_l−Σ_{four prisms} (L_prism^+)_{w,t}.
```
This is the bilinear version of the station projection identity of the two-grid proof: the original entry is 1/9−e, and the block-mean cost is always 1/36. Here w,t are the far choices of r,s in each prism. To enumerate all relative choices, permute the prism order and exchange its two rows to fix r’s four sites to the positive sites with its required color multiset. Enumerate every color order and each of 16 signs for s, and both possible e, discarding only if the two sites already have more than 2−e common near neighbors. This gives 32 geometric rational possibilities. No graph automorphism is presumed.

For the same sites, let y,t be the sector sums, and let u be the dot product of their eleven signs. For fixed signed sums in each sector the possible within-sector dot products are −n_i+|y_i+t_i| through n_i−|y_i−t_i| in steps of four; summing yields an interval with the same step. Each admissible δ here has 1260δ an integer square w². The sign projector plus the rank-one deficit therefore gives off-diagonal
```
 (u−yᵀMt)/56 ± sqrt(δ_r δ_s).
```
Allow both global row signs as well as both signs on the missing term; the checker even takes both overall signs of the candidate off-diagonal. For each population there are 20 rational possibilities, disjoint from all 32 geometric possibilities. Thus neither histogram is realizable.

**Reproduction.** Run `python3 -I -B two.py`, `python3 -I -B three.py`, `python3 -I -B four.py`. The three verifiers independently reconstruct all inputs using the Python standard library. The first two are exact zero-deficit cases; the last uses the missing direction and never equates the wrong pair of projectors.
