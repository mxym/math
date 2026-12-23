# A signed incidence charge for the native 339 centroid across all terminal rank-42 inventories

Zhang, Yongxian.

Scope as in [70c0343d](https://github.com/mxym/math/commit/70c0343d99b6a8e58b1194e9c23911ccdc17c4bc): no Fano, selected palette {026,125,230}, any allowed M,Y,W,t. Let c_C=-1_C be the raw field of a true Hoffman 22-coclique; center raw charge a fields by adding a/9 to every coordinate. S=sum c_C° has S_y=2M/9−a_y, with a_y the number of C containing y, and D=S·S. V is the sum of the F=W−99 genuine native 123 centered fields. G is the sum of ALL native 339 centered fields, u_y the number of raw339 fields taking −2 at y (pointed slot 91). E counts positive-edge 123s; they are paired under f↔D_p+D_q−f. We prove
[
S\cdot(V-G)+7\sum_y a_y u_y+15D\;\le\;\frac{7M}{9}(5F+3E)+\left(21+\frac{28M}{3}\right)R ,
]
where R is the 339 remainder after the established disjoint 22M+231+F+E compulsory outputs. It uses genuine physical endpoint adjacency and the rank42 harmonic rows are not needed for its proof.

1. For each 22-coclique C and x∈C, w=c_C+D_x is one compulsory field (D_x=3e_x−A e_x); on x it is +2, and it has no negative double. For each triangle T the compulsory D_T has no negative double, since a vertex not in T is adjacent to at most one of its sites (λ=1). For each genuine 123 f and negative internal edge pq, w=f+D_p+D_q has only one positive edge pq, so is in a third, disjoint injective collection: w has p,q both positive, and any other positive must be a positive of f avoiding both endpoints. See the prior 339 inventory proof [858e3c5b](https://github.com/mxym/math/commit/858e3c5b) for this partition. The negative edges of each f form a matching (one unmarked, two marked); if two met, the P3 leaves in the standard charge-four norm46 translate would give two positives, impossible. This is the native 123 matching lemma used in the established physical marked-pair pricing. It follows that a single negative neighbor off pq cannot drop from −1 to −2 upon this translation: such a neighbor would give adjacent internal negative edges. Hence the only possible −2 of w is the unique common-neighbor cap of pq, and only if f was zero there.

2. Write m_y for the number of marked *pairs* whose common positive edge contains y, and v_y for the count of negative internal edges through y summed over f. Thus Σm=E and Σv=2(F+E). The actual-pair reserve gives Σa_y m_y≤3R: write δ_f=h_f−l_f for the excess high over low C flags. At a marked pair with primary pq, δ_f+δ_f'=-a_p−a_q (inner products in f+f'=D_p+D_q), and the known sum of all lows minus marked highs is ≤3R; the unmarked lows are nonnegative. No percentage or assumption about actual high flags is made.

3. For every negative edge pq and its unique cap z, C intersects the triangle pqz in at most one vertex. Consequently Σa_y v_y+Σ_edges a_z≤M(F+E). Item 1 shows that Σ_edges a_z≥Σa_y u_y−Σ_res Σ_{h_y=-2}a_y. Here residuals are counted with their actual raw coordinates; this is not an averaged signed character.

4. Let h be any residual 339. It has at most three positive sites counted with multiplicity since Σ_i h_i(h_i+1)=39−33=6; in particular for each C, b=c_C·h≥−3. The native congruence for h−c_C (charge one and raw norm 61−2b) forces b≡5 mod7, so b≥−2. If h_y=−2, then h+D_y has charge4, norm 39+23+2(−14+6)=46 and equals +1 at y. Its defect Σ_i k_i(k_i+1)=2 is now entirely spent; it has neither another positive nor any negative double. Thus h has at most one negative double and all original positives are adjacent to y (D_y=−1 on its neighbors and zero elsewhere). Any C containing y therefore contains none of those positives; b≥2 hence b≥5 by its residue. Writing h° for the centered field, this proves the cap-corrected reserve
[
S\cdot h^\circ-7\sum_{y:h_y=-2}a_y\ge -\frac{28M}{3}.
]
Indeed each raw pair contributes b−7·1_{C contains its negative double}≥−2; centering the charge-2 and charge-3 fields subtracts 22/3 per pair. This permits the cap statistic at no extra cost proportional to M.

5. Finally, the total S-projection of the first compulsory family is 22D−7D=15D since S·D_y=7S_y and Σa_y S_y=−D. That of D_T is zero since each site is in seven triangles. For the negative-edge reconstructions the f terms sum to S·V plus the marked contributions. The latter sum is 7Σm_y S_y by the marked involution, and the D_p+D_q terms further contribute 7Σv_y S_y. Therefore
[
S\cdot G=15D+S\cdot V+7\left[(2M/9)(2F+3E)-\sum_y a_y(m_y+v_y)\right]+\sum_{h\rm\ res}S\cdot h^\circ.
]
Insert steps 2–4. All terms are exact, with only a one-sided nonnegative discarded cap contribution. The result applies beyond the M51/Y24 or Y16 slices, and is not itself a graph exclusion.