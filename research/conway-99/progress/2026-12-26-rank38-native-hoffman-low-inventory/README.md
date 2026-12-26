# A genuine independent-shore 339 surplus at the minimum native Hoffman inventories

Zhang, Yongxian

Work throughout original rank 38. Write J=C222 for physical native 22-cocliques, m8 for their pairs intersecting in eight, U for the unoriented actual native unit 028 lines, S=C123−99 for genuine native 123s, E for the number with a negative edge in their six negative sites (sum +11), and L=C339−231−22J. The previously published [physical 339 inventory](../2026-12-21-native028-positive-edge-high-shell-transport/README.md) gives L≥S+E: the S+E transported fields are actual sum-33 nontriangle 339s with an edge in their negative shore. The [unique 042 stock](../2026-12-25-rank38-unique-042-stock/README.md) gives m8≤U and m8≥2J−9.

Here are whole-rank conditional cuts, with no extra ordinary marker absences:
~~~
J=5, U=1       => L≥S+E+7;
J=6, U=3       => L≥S+E+7;
J=7, U=5       => L≥S+E+11;
J=8            => U≥8.
~~~
In the first three rows it suffices to assume m8 at the given value rather than U. The first three arguments also apply to a selected 5,6,7-block subfamily with this internal number of eight-pairs, even if other blocks exist. The last conclusion needs all eight, not just a selected list.

## The disjoint price

For a triple of distinct native blocks A,B,C meeting pairwise in one, W=1−1_A−1_B−1_C has sum 33 and square 39 and is native (the affine all-ones shift preserves original eligibility). If their three pair-intersection points are distinct, W is unit with its negative set precisely those three points. The negatives are independent, since any two belong to a common block. W belongs to none of the literal 231 triangle stations or the 22J fields with a negative double, nor any of the S+E transported nontriangle fields with a negative edge. Distinct nonconcurrent triangles on a subfamily having fewer than nine eight-pairs give distinct W. Indeed, if another triple had the same indicator sum, a block in the first but not the second has dot product 22+1+1=24 with the sum. It must meet all three on the other side in eight. Thus there can be no common block, and all nine cross pairs would have to be eight-pairs. This is the direct distinctness argument of the [three-Hoffman-sum theorem](../2026-12-22-six-hoffman-triad-sum-matching.md); no assumed global triangle count or last-six hypothesis enters.

Let n(x) count selected blocks through x, and call the graph on their labels with edges for intersection eight G. The raw degree sum on a particular H_i is J−1+7r_i, r_i=deg_G(i). Also the number of one-overlap triangles is
~~~
binom(J,3)−m8(J−2)+sum_i binom(r_i,2)−number_of_triangles(G).
~~~

* J=5,m8=1. The actual field n−1 has sum 11, square 23, and minimum coordinate at least −1. It is not a negated literal station and therefore is signed-unit by the native 123 classification. Consequently no point is in three blocks and all seven one-overlap triangles are nonconcurrent.
* J=6,m8=3. The field n−1 has sum 33 and square 39, minimum −1. Writing x=W(p), the defect sum x(x−1)=6 allows only −1,0,1,2,3. A +3 would use the entire budget leaving no negative neighbor, contrary to AW(p)=6−12=−6. If there were two or more positive doubles, at most one negative station would remain, but any double needs neighbor sum −2. Therefore there is at most one triple-occupancy point and no quadruple. Each graph with six vertices and three eight-edges has at least eight independent triples (equivalently the eight graph's complement has ≥8 triangles): the formula gives 20−12 plus a nonnegative sum of wedges minus triangles. At least seven are nonconcurrent.
* J=7,m8=5. The field V=2·1−n has sum 44 and square 46. The defect sum V(x)(V(x)−1)=2 gives exactly one exception: a single hole (V=2) or a single triple (V=−1), all other sites of multiplicity 1 or 2. No n exceeds three. On block i the number of singleton sites is 22−(6+7r_i)+1[i contains the triple], hence r_i≤2. With seven vertices and five edges at least three vertices have degree two, and there is at most one triangle in the eight-graph (two triangles in maximum degree two would use six edges). The formula gives at least 35−25+3−1=12 one-overlap triangles; at most one can be concurrent. This supplies at least eleven additional independent-shore 339s.
* J=8,m8=7. The field 2·1−n has sum and square both 22, hence is a native Hoffman indicator H*. Since all eight blocks were listed H* is one of them. Its product with n equals 44−22=22. But that listed block contributes its own 22 plus at least one from each other block, a contradiction. Thus m8 cannot equal the published minimum seven for eight blocks; U≥m8≥8.

These are conditional native stock gaps, not a proof that any one of the four primary rank-38 branches is empty.

