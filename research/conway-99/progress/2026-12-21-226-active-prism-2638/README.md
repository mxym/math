# At most seven clean charge-two squares through any edge with at most five prisms

Zhang, Yongxian

In a hypothetical SRG(99,14,1,2), call a square active if it carries a genuine clean \(226\) field (the positive diagonal is nonadjacent, both hats are zero). Assume that the **graph-wide** true unit counts 018, 024, 026 and 121 all vanish. There is no rank or negative-triangle hypothesis. An edge contained in at most five induced triangular prisms as a rung belongs to at most seven active squares. Consequently the literal clean positive-charge \(226\) population is at most **2,638**. On any branch with \(U_{226}\ge4755\), there are at least **2,117 dirty** \(226\) fields. The previous 2,772 bound did not need these shell absences.

## The additional exact pair restrictions

Use the [active-square row model and exact checker](../../unpublished-neighbor-sieve/shared-norm-18/active-square-eight-all.md) for a fixed physical edge \(p z\), with the same labels, two wing involutions, candidate \(X_i\), far-neighbor row \(R_i\), far-negative set \(F_i\), and cut \(C_i\). On two distinct active indices \(i,j\), orient both clean fields to be positive at \(p\) by their opposite-diagonal switch. They are distinct because their other positive points \(q_i,q_j\) are distinct. Put \(a=[q_i\in F_j]\) and \(b=[q_j\in F_i]\), the two flags denoted by \(h\) in the old pair model. Their inner product is exactly
\[
d=4+|X_i\cap X_j|+|F_i\cap F_j|-a-b.
\]
The contribution at \(p\) is one. In its fourteen neighbors each zero set is \(\{z\}\cup X_\bullet\) of size six, giving common negatives \(3+|X_i\cap X_j|\). In the far seats the only non-common-negative contributions are the two displayed opposite-sign conflicts. Their neutral difference thus has squared norm \(52-2d\), and its doubled coordinates are exactly those conflicts.

The standard neutral floor 14 gives \(d\le19\). If the difference has a double, shift its station with the sign that lowers the cost by five, then negate if needed to put the resulting charge at \(+1\). A charge-one field of cost at most 19 is impossible: a positive double shifts to neutral norm at most 10, a negative double to charge-two norm at most 18, and a unit of cost at most 19 has at most four positives and at least eleven more negatives; the negative sites need at least two positives each, exceeding \(2{4\choose2}\) positive-pair slots. Higher amplitudes are excluded by the same even stronger station estimates. Hence \(d\ge15\) allows no conflict, and \(d=14\) cannot survive a conflict either. With no conflict \(d=14\) gives forbidden 024. At \(d=13\), we get either forbidden genuine 026 or, upon removal of a double, a charge-one norm-21 field. Such a field is genuine (its positive double would shift to neutral norm 12 and its negative double to charge-two norm 20), so it gives forbidden 121. At \(d=17\), we get forbidden genuine 018, since conflicts have already been ruled out. The exact additional pair filter is therefore
\[
d\notin\{13,14,17\},\qquad d\le19,\qquad (a+b>0)\ \Longrightarrow\ d\le14.
\]
All existing row restrictions, exhaustive generation, and verified representative reductions are retained. None of the old exclusions needs to be strengthened by assuming a completion of a residual model.

## Complete check and graph-wide consequence

The color-alternating wing matchings have a double-edge component exactly for each induced triangular prism with rung \(p z\): its two within-wing mate edges and the two cross-rungs provide its four private prism vertices. Conversely that prism gives the double component. In the old classification by half-length partition of six, the number of parts equal to one is thus exactly the number of these prisms. The checker attached here rejects every eight-index choice for each partition other than the all-double partition with six unit parts. In the order below the orbit numbers are
\[
50,45,40,34,18,42,20,11,22,13
\]
(total 295). It is the old checker with the additional integer pair-angle test and target size eight, with the corresponding orbit counts asserted. Run, with Python and NumPy 2:
```
for p in 6 5,1 4,2 4,1,1 3,3 3,2,1 3,1,1,1 2,2,2 2,2,1,1 2,1,1,1,1; do
  OPENBLAS_NUM_THREADS=1 python3 verify.py "$p" || exit 1
done
```
No floating-point feasibility evaluation is used. The bitwise union of compatibility rows is computed in chunks to limit temporary memory; this does not alter the exact search. The ten-partition run rejected all 295 eight-index orbits. A separate root replay checked all 50 orbits of partition `(6,)` and all 13 orbits of partition `(2,1,1,1,1)` with zero compatible selections (the latter in two disjoint replay ranges). This calculation does not test the all-double partition; keep the old unconditional at-most-eight result for edges with six prisms. The additional partition `2,1,1,1,1` gives 30,528 rows at each of its four sites in the length-four component and 53,424 rows at each of the eight other sites.

The [absolute prism packing bound](../../rook-array-exclusion/triangle-pair-packing.md) is \(P_{\mathrm{prism}}\le851\). Each prism contributes at its three rungs. Therefore at most \(\lfloor3\cdot851/6\rfloor=425\) of the 693 edges can have six prisms. The sum of active-square incidences over graph edges is at most \(7\cdot693+425=5276\). Each active square uses four edges, giving at most 1,319 active squares, and the [unconditional fixed-diagonal clean uniqueness](../../unpublished-neighbor-sieve/shared-norm-18/norm16-height-two-edge.md) together with the switch gives exactly two clean fields per active square. Thus \(Z_0\le2638\), so \(U_{226}\ge4755\) entails \(Z_1+Z_2\ge2117\). This is a population refinement, not an exclusion of the support.
