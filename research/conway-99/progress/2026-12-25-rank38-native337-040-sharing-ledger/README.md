# Three-triangle 040s, actual 337 leaves, and nonliteral prism payments on the same inventory

Zhang, Yongxian

Rank 38 without raw 016,026. Use the [four shapes of active 042-axis components](../2026-12-25-rank38-native337-active-axis-components/README.md), not a hypothetical collection of independently realizable bounds. In the bipartite graph of actual 337s and their literal negative-triangle involutions, t_b is the degree and B_j counts degree j fields, 0≤j≤7. S1,S2,S3,S4 are the sums of the common physical receipt multiplicities n_C over isolated-axis, single-edge, three-leaf-star and double-star components. Set W=Σ_b binom(t_b,2)=S1+4S2+9S3+14S4 and T=Σ_b t_b. Y_j, j=1,2,3, counts **oriented actual raw neutral 040s** with j positive triangles. The [unrestricted 040 two-transfer](../2026-12-24-unrestricted-040-triangle-337-quadratic.md) gives W=Y2+3Y3 and Y1+2Y2+3Y3=31B−T on this face. In particular, do not silently restrict these q's to unit fields.

## Exact physical matching on a receipt axis

For a triangle-difference h and one representation h=A_T−A_U, write u=(A_T+A_U)/2 with A_T=N_T+1/3. A receipt x−y=h has midpoint z. Its associated 040 is q=u−z. Indeed x=A_T−q, y=A_U−q; its two positive triangles T,U produce the wedge whose true center is −z−u. These shifts are exact centered/raw conversions. Let l_h count unordered pairs of different real receipt midpoints z,z′ on h such that z+z′=−A_V for some literal triangle V.

If q has a third positive triangle V, all its positive triangles are mutually anticomplete by the 040 transport. Both x and y are negative throughout V. Reflect both in V and interchange them, obtaining another receipt on the oriented h with midpoint z′=−A_V−z. It differs from z by its opposite, nonzero finite direction. Conversely the equality of midpoint sums gives both literal charged splittings x+y′=y+x′=−A_V. Both x and y are negative on V; the negative-triangle theorem forces V anticomplete to both T and U since y is negative on T and x on U. Consequently q has V positive. This works for every one of the k_h representations of h. Each fixed z has at most one such partner: fixing one representation q already has two positive triangles and permits at most one further triangle, which fixes z′. Thus these are matching edges on the actual midpoint set.

Every pair contributes two marked midpoints on each of k_h representations; a 040 with three positive triangles contributes three unordered choices of its first two positive triangles, each once. Consequently

    3Y3 = 2 Σ_h k_h l_h .

Here z²=31/2, hence a matching pair has half squared distance ||z−z′||²/2=(62−28)/2=17. Transport across an axis-graph edge by z↦−z+g/2 preserves the distance. Every k=3 axis has all its pairs at half distance ≤12 by the six-block theorem. Therefore these pairs occur **only** on isolated vertices or single edges, never on stars or double stars. In particular

    3Y3 ≤ S1+4S2,       9S3+14S4 ≤ Y2.

No claim that the opposite end of a single-edge component has a *literal* matching follows just from preserving distance 17.

## Degree zero, degree one, and a local triple packing

For a negative triangle U of b, the zero triangles of b anticomplete to U are in bijection with all negative triangles other than U of its reflected neighbor c. Indeed on those blind sites reflection is raw c=−1−b, and every other negative triangle of c is anticomplete to U. For a zero triangle F of b the raw field q=A_F−b (in centered notation) has one positive triangle F plus exactly the negative triangles of b anticomplete to F. In particular a degree-zero b has **31 different** q of type Y1; any one of these determines its source, since its unique positive triangle F recovers b. The 30 zero flags of a degree-one b, with unique neighbor c, give exactly t_c−1 type Y2 and 31−t_c type Y1. More generally at most Σ_(c neighbor b)(t_c−1)≤6t_b of its 31−t_b zero triangles have any such further triangle. This proves

    Y1 ≥ 31B0+24B1+17B2+10B3+3B4.

In particular these raw 31-per-field tickets include nonunit near-root 040s; the old 7-per-field bound on the *unit* tickets is different. If ℓ_b denotes the number of degree-one neighbors of b, the wedges with at least one degree-one endpoint number exactly L=Σ_b [ℓ_b(t_b−ℓ_b)+binom(ℓ_b,2)]. Each uses k=1 since a leaf cannot have two common neighbors with another field. Its q cannot have a third positive triangle V: the leaf endpoint would have V and one of T,U negative. Thus the **disjoint-stock cut** strengthens to

    3Y3 + L ≤ S1+4S2.

For each actual b, consider other fields b′ sharing exactly three literal neighbors with b. Each yields a triple among the t_b distinct neighbors. No two such triples can have two elements c,d in common, including the identical-triple case. Otherwise the axis for c,d has three true centers b,b′,b″ and hence k=3. At it the two distinct axes of (b,b′) and (b,b″) are both adjacent k3 axes, contrary to the active-component classification. They are indeed different lines: a repeated signed direction would give identical endpoints or three distinct collinear points on the same sphere. A family of triples intersecting pairwise in at most one point on j≤7 elements has maxima 0,0,0,1,1,2,4,7. The usual point-degree packing bound gives the upper values except j=5, where after two triples their union is all five, so a third cannot avoid sharing a pair. Each k3 actual receipt counts one pair b,b′, and has two endpoints. Therefore

    2(S3+2S4) ≤ B3+B4+2B5+4B6+7B7.

## Replacing the large raw charged shell with actual zero-prism tickets

For each field b let f_b count far zero triangles, those missing both roots. Form a graph J_b on these triangles, edges joining prism mates. Its edges are **all** zero prisms by the [zero-prism cleanliness theorem](../2026-12-21-337-zero-prisms-clean.md). Let m_(b,g) count these prisms with the same nonliteral charged image g. It is ≤3 and the partner c switched across one such prism is determined by b,g, independently of the prism; c is also zero on each. In particular each paid splitting on two given prisms is counted once at each endpoint. The four-shape inverse gives

    2S3+S4 ≤ (1/2) Σ_(b,g) binom(m_(b,g),2) ≤ (1/2) Σ_b f_b ≤ (31B−T)/2.

For the middle inequality use the [unit 040 opposite-shore theorem](../2026-12-20-337-unit40-triangle.md). A far-zero face F corresponds to the oriented unit 040 d=b−A_F with F negative; its degree in J_b is exactly the number of positive triangles of d. If an unoriented unit 040 has x,y triangles on its two shores, then x,y≤3, x+y≤4, so xy≤x+y. Each such line contributes xy to the total number of J_b edges over all b, and x+y to Σ f_b. Finally binom(m,2)≤m for 0≤m≤3. This bounds payments, not all possible decompositions of the raw 339 shell.

A further population-sensitive price counts the **distinguished** endpoint c_i of each paid k3 receipt, negative on both third triangles T_i,U_i. At each of its two zero prisms one face is anticomplete to T_i and the other to U_i; each face therefore has at least one anticomplete negative triangle in c_i. Both endpoints of a double-star payment qualify in their respective six-field descriptions (the central-edge equality H=0 says they are exactly the same splitting with distinguished endpoints reversed). A star has at least two payments; in this marked count a fixed field, g and pair of its prisms determines at most one occurrence, by the four-shape inverse. Thus count usable prism pairs at fields of degree at least two. Call a J_b face qualified when it has an anticomplete negative triangle of b and nonzero degree in J_b; both ends of every paying prism are qualified. Using binom(m,2)≤m for the subcollection of prisms having qualified faces, the number of distinguished tickets is at most one half of the sum of J_b-degrees at qualified faces of t_b≥2. For such a face F, d=b−A_F has at least two negative triangles; since both shores total ≤4 its J_b-degree is at most two. Consequently

    2(S3+S4) ≤ Σ_(b:t_b≥2) f_b ≤ Σ_(j≥2) (31−j) B_j.

More explicitly, if U_xy counts physical **unoriented unit** 040 lines with min(x,y),max(x,y) triangles on their shores (indices listed in ascending order), the same half-degree accounting gives

    2(S3+S4) ≤ U12 + 4U22 + (3/2)U13 .

Indeed a sign choice with negative-triangle count a≥2 and positive-triangle count d≥1 contributes ad/2; both orientations are counted when both sides qualify. These are separate upper bounds, not independent demands.

No positive global lower bound on T follows. Many real 337s can in principle belong to B0; they have the stated individual raw and unit 040 prices even though they contribute zero to W. Replay the counts by `python -I verify.py`.
