# Common-positive genuine 226s: a 30-dimensional physical residual forces disjoint near pairs

Zhang, Yongxian

Fix one positive vertex p, **not** the whole positive pair and not a negative cap. Write s=||b−b'||²/2 for actual genuine 226 fields. At every rank and on every palette an s>16 family at p has at most **119** members; for s>17 and s>18 the caps are **42** and **15**. The remaining positive vertex is free to vary or repeat. Hence for all genuine 226s in the graph,
~~~
2G226 ≤ 99 K_l + 4 M_l,     (l,K_l)=(16,119),(17,42),(18,15),
~~~
where M_l is the maximum number of disjoint pairs of fields sharing at least one positive and having s≤l. The three matchings need not coincide.

On the first rank-38 entrance lacking genuine 016,024,121,228,230 (including the six-marker L+226 support), three original-221 prices give:
~~~
N018 ≤500:   G226 ≥7944,     M16 ≥1027, M17 ≥2933, M18 ≥3601.
N018 ≤550:   G226 ≥7660,     M16 ≥ 885, M17 ≥2791, M18 ≥3459.
Unrestricted N018:   G226 + 6 N018 ≥10937.
~~~
No palette is declared eliminated by these necessary demands. The common-positive matchings do not require a shared negative cap and are not the same as the [negative-cap invoice](https://github.com/mxym/math/commit/42274052bbb80da291431cab142e1a459056cbeb). The individual radius spectrum is detailed below; in particular the theorem does **not** relabel all near differences as true unit axes.

### Physical projection at p

A charge-two norm-26 b has exactly two nonadjacent positive sites, 24 negatives, sum −22, and (A+4I)b=−4·1. Inside N(p), the seven mate edges contain exactly 8 negative and 6 zero points. Write n for their binary negative mask. The number t of mate edges with *both* endpoints negative is c(b)+m(b) as in the [226 structure and its two caps](https://github.com/mxym/math/commit/659ffdf4b32261ba1a2baa1a83e78409fcca55f2): the c common negative sites pair with distinct exclusive leaves, and there are m≤1 additional exclusive negative mate edges. Hence 1≤t≤3, and there are t−1 wholly zero mate edges. The 84 far sites are indexed by the nonmate pairs of N(p) by the SRG common-neighbor numbers, with 14×84 incidence matrix X. Let f be b on the far sites: it has **one positive, sixteen negatives** and sum −15.

Write M for the mate involution and σ=(I+M)n/2−(4/7)·1, η=(I−M)n/2; these zero-sum vectors have dimensions 6 and 7 and are orthogonal. The near equation is
~~~
Xf=−5·1+(4I+M)n = −(15/7)·1 +5σ+3η.
~~~
Since XXᵗ=11I+J−M, the real projection of f to ker X is u=f+(5/28)·1−Xᵗ(σ/2+η/4). The far adjacency B satisfies BXᵗ=2J−Xᵗ(I+M), and on ker X satisfies B²=12I−B by the two off-diagonal/full far blocks of A²=12I−A+2J. On im Xᵗ its eigenvalues are 12 (once), −2 (six), 0 (seven). Its trace is zero, so the complementary 70 dimensions have eigenvalues 3,−4 of multiplicities 40 and 30 respectively. The far equation (B+4I)f=−4·1+Xᵗn shows u is in the **same 30-dimensional real space for every b**. Coordinate normalization is the real dot product, not a congruence.

The common centroid obtained by fixing the three block means has squared residual radius 26−1−64/14−225/84=71/4. Between any pair,
~~~
u_i·u_j = 71/4 − s − (7/2)σ_i·σ_j − (7/4)η_i·η_j.
||σ_i||²=t_i−4/7;   ||η_i||²=4−t_i;   ||u_i||²=(51−7t_i)/4.
~~~
Index the paired near mask by (a,b) on seven cells, the cell sum and signed endpoint difference in each, so σ_i·σ_j=a_i·a_j/2−32/7 and η_i·η_j=b_i·b_j/2. Two further genuine vectors in dimension six are the centered length-seven indicator of fully negative cells and the centered indicator of fully zero cells. Their mixed inner products are recoverable from cell-type intersections.

### Exhaustive pair signatures and exact positive kernels

There are 448,1680,840 possible masks at t=1,2,3. For each fixed t the full signed-permutation group of seven cells is transitive on these masks: permute the wholly negative, wholly zero, and mixed cells, and swap the two endpoints of each mixed cell as needed. This is only coordinate relabeling, never a claimed graph symmetry. The verifier fixes one left mask per population type, scans **every** right mask of type at least its own, and computes 131 signatures; all mathematical constraints used are symmetric in the two masks. We allow repeated masks. At every signature all integer s from l+1 through 25 are tested: if p is a common positive, b+b'−d_p has charge three and norm 83−2s, which is at least 33. Only exact Cauchy on u and f_i·f_j≥−2 (one positive per f) are used to discard individual rows. Nothing in this procedure claims extendibility of a retained signature.

For a vector in dimension d the zonal harmonic kernel of degree k≤3 is implemented by homogenizing the normalized Gegenbauer polynomial: P_0=1, P_1=inner product x, P_k=((2k+d−4)xP_(k−1)−(k−1)r t P_(k−2))/(k+d−3), with r,t the two squared lengths. It is positive semidefinite as the Gram kernel of symmetric traceless powers, including unequal-length and zero vectors. The verifier takes products of these kernels on σ,η,u and the two centered cell indicators, together with rank-one sign/weight kernels on the three populations. Normalizing the vectors by a positive scale throughout preserves positivity. The integer weights in p16.json, p17.json and p18.json sum such kernels with nonnegative coefficients. If the largest off-diagonal is −w<0 and the largest diagonal is d, the all-ones quadratic form yields m≤1+d/w. No optimization or floating point is used for verification. The respective noninteger caps are below 120,43,16. To get the matching claim, delete the 2M_l endpoints of a maximal maximum-size matching; each endpoint contributes exactly two positive incidences, while there are at most 99K_l remaining incidences.

### What the near pairs can actually pay

On L+226, for s≤16 the only possible half-distances are **7,9,10,11,14,15,16**. Norm 16,24 are empty here: a neutral double at either length shifts below the charge-one minimum 21, and the ordinary unit shells are absent. Norm 26 is empty too: a double would shift to charge-one norm 21, which is necessarily a genuine 121 and is absent. All differences through s=11 are unit. A radius-7 pair cannot have the entire positive pair in common by the [Fano transverse theorem](https://github.com/mxym/math/commit/e3967acf397abde42eb85f1161c44bf72d200dd2); it shares exactly one positive root, and the global number of such unordered pairs is at most **F·N018**.

Here are details of this last invoice. Write A,B for the positive/negative Fano shores of the difference, x∈A,y∈B for the two different positive roots, p for the common positive. Its two mothers are respectively positive on {p,x},{p,y} and negative on (B minus y)∪R,(A minus x)∪R with |R|=18. This uses the unit difference, so the differing positive is zero in the other mother. For an exterior site let k be its common number of neighbors in A/B: it is 0 on the 15 blind sites D, 1 on the 70 bright sites. Summing the first mother's equation over A gives k(R)=8+k(p): the B side contributes −4·6, the +4 diagonal contributes +4 at x, and the total is −28. Hence |R∩D|=10−k(p). Subtract the Hoffman field −1_(B∪D) from that first mother, or −1_(A∪D) from the second, obtaining the same neutral U=1_p+1_x+1_y+1_D−1_R. Its squared norm is 3+15+18−2(10−k(p))+2[ p∈D ]=18. Thus U is signed-unit, p cannot be blind (would give a double), its two Fano-supported coordinates x,y are positive with one on each shore, and the nine negative coordinates are all exterior. For fixed unoriented Fano and unoriented 018, at most one sign of the latter can satisfy that profile. Their two actual Hoffman translates therefore recover the unordered pair uniquely. This is an all-rank injection; the supply F·N018 need not be saturated.

For larger s do not silently assume the difference δ is unit: since p is common, a +2 and a −2, if present, must be respectively the two distinct other positive sites, at most one of each. Orient any nonunit δ to have +2 at x. Then T=d_x−δ has charge one and norm 2s−5, i.e. raw 123,125,127 at s=14,15,16. If T has a positive double at y it requires exactly the opposite double of δ at a *nonneighbor* y of x; subtracting d_y gives an actual neutral field of norm 2s−14, respectively 14,16,18. Thus that subcase is impossible at s=15 on L+226, and pays an actual Fano or 018 at s=14 or 16. If T has a negative double at z, adding d_z gives charge two of norm 2s−6, respectively 22,24,26. The first is impossible by the +1 value at z in the required all-nonpositive equality field; the second by the empty charge-two norm-24 result; the last pays a true 226. Larger absolute entries are impossible for T: a +3 at z would require residual charge-zero norm ≤8 and hence T=d_z, whose value at x=1 is impossible; a −3 shifted by d_z is below the charge-two minimum. Thus the rest of the nonunit cases use genuine 123,125,127, not their whole raw stocks. This is a classification of physical payments only; no unit multiplicity is asserted except the Fano reconstruction above.

### Reproduction

Run `python3 -IB verify.py` for the all-rank ball and `python3 -IB price221.py` from the pinned repository layout for the three original-221 rational prices. The latter also accepts the five original paths used by the [sparse-support price](https://github.com/mxym/math/commit/24b6f0e4da0f0792c7c3cb8fe9f609adefd5593e). Each spans the whole permitted D=0 (conservative 0..12) and J=0..42, with no unproved exclusion of a genuine 123. Prices use the collapsed missing-marker atoms and, only in the first two cases, the given upper bound on N. No release or whole-graph nonexistence claim is made.
