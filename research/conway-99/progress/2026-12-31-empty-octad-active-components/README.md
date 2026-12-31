# Activity propagates across an empty native octad: 24 orthogonal dimensions

Zhang, Yongxian

Suppose a hypothetical rank-38 Conway SRG has eight distinct original-native Hoffman 22-labels whose indicators sum to zero modulo two and whose pair intersections all have size eight. If neither genuine 127 nor genuine 226 occurs, then the span L of *all* its genuine 018 fields has **real codimension at least 24** in the centered 44-dimensional negative eigenspace. This is a hard orthogonality result: no 018 vectors are discarded. We do not bound the span of the native labels by replacing it with the annihilator of L. No assumption is made on ordinary 016, genuine 020, 121 or 337.

Use the [empty-octad residual geometry](https://github.com/mxym/math/commit/f4b12e8d33e69d3a7bfec46389a2eed71ab229fd) and the companion [22 four-site/21-dimensional bound](../2026-12-31-empty-octad-four-sites-22/). For b sites with a four-label mark we have b in {22,25,28,31,34}. Each of their four-subsets occurs only once. Complementary marks occur exactly on adjacent pairs, forming a matching. Write k for the number of its edges, u=b−2k for the number of unmatched marks, and p=b−k for the number of distinct *partitions* (identify a mark and its complementary four-subset). In particular (b,k)=(22,11) is excluded by the companion proof. All eight centered labels are perpendicular to L and span eight dimensions. Every 018 vanishes at each unmatched site and takes opposite values at the two sites of a matched edge. We use the stronger actual splitting behind this last relation.

## A physical activity split

Write c_i for the indicator of label i, d_x=(3I−A)e_x for the usual station field, and set
~~~
 z_M = χ_M − 1/2·1_8,                   X_M = Σ_i z_M(i)c_i .
~~~
Choose a side M_i of each matched partition and call its site x_i; let the complementary site be y_i. Put Z_i=d_yi−d_xi+X_Mi. Call this pair active if some actual f in the genuine 018 population has nonzero entry at x_i. Change its sign so f(x_i)=−1. The original-native 123 attached to x_i is Y_i=d_xi−X_Mi, and the actual negative-seven reflection gives f+g=d_yi−Y_i=Z_i for another genuine 018 g: among the neighbors of x_i a positive root of Y_i must have a four-mark disjoint from M_i, hence is precisely y_i. This is the actual 018 reflection in the cited residual proof; its hypotheses are missing 127 and 226. Thus an active Z_i belongs to L. For an inactive pair, both station evaluations vanish on all 018s, hence Z_i is perpendicular to L. At an unmatched site x the centered station direction is also perpendicular to L.

Let m_ij=|M_i∩M_j|−2 = z_Mi·z_Mj. Distinct partitions have m_ij=−1,0 or 1. No graph edge joins two different marked pairs or such a pair to an unmatched four-site. For a neutral field W, d_x·W=7W(x). The Gram of the label indicators is 14I+8J, so X_Mi·X_Mj=14m_ij. On x_j,y_j, X_Mi has values m_ij,−m_ij. The station differences from different pairs are perpendicular (no edges, and all constant terms cancel). Consequently
~~~
 Z_i·Z_j=−14m_ij  (i≠j),       Z_i²=28,
 Z_i·d_x=7(|M_i∩mark(x)|−2)   (x an unmatched four-site).
~~~
In the last equality, the station difference similarly vanishes at x. Therefore every active partition is orthogonal in the *ordinary real* z inner product to **every** other partition representing a nonactive or an unmatched site. In particular the two parts of this split are orthogonal for the binary form of intersection parity.

## How many pairs can be active?

Identify the 35 four-subsets modulo complement with the nonzero singular points of the six-dimensional binary space of even subsets of eight labels modulo the all-ones vector. Its alternating form is parity of intersection, its quadratic form is weight/2 modulo two. The form is nondegenerate: the radical before quotient consists exactly of the zero and all-ones vectors. Write a for the number of active pairs.

If p≥11 and a and p−a are both at least four, both sides span at least three binary dimensions; by orthogonality each span is the orthogonal complement of the other and has exactly dimension three. Since p≥11, one span contains at least six nonzero singular points. A quadratic function on three binary variables which is nonzero somewhere is nonzero at least twice: the sum of its values modulo two vanishes term by term. Therefore the quadratic form is identically zero on this three-space, which is totally isotropic and is its own orthogonal complement. All chosen points would then lie among its seven nonzero points, impossible. Thus when p≥13 and there are at least four inactive partitions, a≤3. If two of these were active, the p−a≥10 inactive partitions would be common real normals to both. But two distinct four-subset partitions have exactly nine common real-normal partitions (count all 35 and test intersection size two; verify.py checks all 595 choices). Hence **a≤1** in this range.

If u=1 or 2, the parity of the total mark coverage by the u unmatched sites is constant across the eight labels, since the coverage from the k matched pairs is constant (k) and all total four-site degrees have the same parity by the population formula. One four-mark cannot have constant bits. Two distinct noncomplementary marks cannot have constant XOR. These cases are impossible. At (b,k,u)=(25,11,3), the three distinct unmatched partitions sum to zero in the binary space by the same parity argument. They are the three nonzero points of a totally singular line (a two-space). Its orthogonal complement contains exactly eleven singular points in all, including those three, as checked for all singular lines in verify.py. Thus the number of active partitions is at most eight. Since p=14 this leaves at least six inactive, giving a≤1 here too.

## Additional hard rank and the two possible tight frames

Use the scaled residual station Gram from the cited empty-octad proof, before deleting any marked stations:
~~~
 (9/2)[6I−2A−ZZᵀ],       rows of Z are z_M at all b individual sites.
~~~
Here A is the matching adjacency. Keep the sum of the endpoint stations of each active pair, both separate stations of every inactive pair, and all unmatched stations. These b−a independent coefficient directions are perpendicular to L after projection away from the eight labels. Their residual Gram can have nullity; they are not asserted to be independent as graph fields. The matrix 6I−2A is positive definite and respects these coefficient directions. After whitening by its restricted inverse square root, the nonzero eigenvalues of the subtracted part are those of
~~~
 P = (1/6) Σ_unmatched z zᵀ  +  (1/4) Σ_inactive pairs z zᵀ.
~~~
Indeed on an inactive edge the normalized difference has mark row √2 z and eigenvalue eight; the mark row on *every* edge sum is zero. Hence P is PSD with eigenvalues at most one. Its trace is u/3+(k−a)/2=(2b−k−3a)/6. The new residual nullity is exactly the multiplicity of one in P. If a≤1 its range lies in the (7−a)-dimensional subspace of the zero-sum eight-coordinate space orthogonal to the active marks, by the real orthogonality proved above. Adding the eight original dimensions gives codimension at least b+1.

For b=22 we have k≤9 by the earlier exclusion of eleven pairs and the u=2 exclusion. Thus p≥13,u≥4,a≤1, giving codimension ≥23. The only way to attain exactly 23 is P equal to the identity on the entire 7−a space, since its other eigenvalues lie in [0,1]. Equality of the traces forces k=2+3a. Both possibilities are impossible:

* **a=0,k=2.** Evaluate P on e_i−e_j for each pair of label coordinates. Write U_ij,I_ij for the counts of unmatched marks and inactive pairs separating the labels. The identity gives 2U_ij+3I_ij=24. Thus every I_ij is even, so the XOR of the two matched partitions is zero modulo the all-ones vector. This would repeat a partition.
* **a=1,k=5.** Split the eight labels into the two halves of the active partition. In either half a centered 2:2 split (entries ±1/2) is, up to sign, one of three mutually orthogonal unit vectors in the corresponding zero-sum three-space. Thus the 18 possible real-normal partitions, each dividing both halves 2:2, have vectors (e_i,±e_j), one for each sign and each of nine cells. A cell's two signs must have equal weights for P to be the identity on the six-space: their signed difference is its cross-block (i,j) entry. Each sign has weight zero, 1/6 for an unmatched site, or 1/4 for an inactive matched edge. In each row and column, if m cells have both signs of weight 1/4 and n have both signs of weight 1/6, the diagonal equation is 3m+2n=6. Four inactive edges in all mean exactly two distinct cells of the first kind. Every row and column containing one such cell must have two; the two would therefore need to share both their row and column. Contradiction.

At b=25, k≤11, and u≥5 except the three-site case treated above. Thus p≥14,a≤1 and codimension is at least 26. At b=28 we likewise have p≥14,a≤1 and codimension ≥29 if u≥4, while u=2 is impossible. The case u=0 is excluded below. For b≥31 even the original estimate is ≥8+b/2 and therefore at least 24. This proves the claimed bound once the last physical case is checked.

## All fourteen complementary pairs at b=28

Write a_6 and h for the numbers of six-/eight-sites (not active pairs). Then a_6+2h=2 and every label belongs to exactly 14 four-marks. The four-mark formula 14=17−2a_6+2d_i−3h gives 2d_i=1−h for the missing-pair degree of every label. Thus h=1 and a_6=0. There are fourteen distinct partitions. Each pair of labels belongs to exactly 7−c_ij two-marks, where c_ij counts chosen partitions putting i,j together. In the four omitted labels of any four-site, all two-sites available total 10−t, with t the number of other selected partitions meeting an orientation of this partition oddly: summing the six pair counts gives 42−6−2·13−t. The complementary four-site supplies one neighbor in each missing label, leaving exactly six distinct two-site neighbors with degree three in each of the four omitted labels. In particular t≤4. The number of two-sites common to two omitted sides cannot exceed 2+(4−t_i)+(4−t_j), since only 4−t_i and 4−t_j available sites, respectively, can be skipped by the two four-sites and their common-neighbor count is at most two.

At least two partitions meet oddly (otherwise all fourteen would lie in a totally isotropic space of dimension ≤3). Represent each partition by the side avoiding the eighth label and normalize one odd pair to masks 15 and 23, choosing sides with intersection three before relabeling. Their union has five sites, so an eighth label outside both always exists. Increasing combinations cover all twelve additional partitions, with pruning only when a degree would exceed four. The degree test leaves 12 configurations. All 12 have nonnegative pair availabilities; none passes the common-neighbor inequalities for both side choices. No symmetry of the hypothetical graph has been assumed. The program is adapted from the companion eleven-pair proof, with the family size, capacity 7 and all expected counts changed.

**Replay:** python3 -IB verify.py (Python standard library and a C++17 compiler). The code checks the entire small binary space, the remaining population cases and both finite critical computations. The projection and local area arguments above give the graph-to-test implications.
