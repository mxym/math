# No distant 230 pair shares twelve nonendpoint middles of the lone Fano line

Zhang, Yongxian

Fix a maximal extension of a hypothetical SRG(99,14,1,2) with exactly one eligible neutral014 line r. Let b and c be actual true charge-two norm-30 fields, each with independent four-point positive shore. Suppose each makes angle eight to both Fano endpoint cocliques. If their ordinary dot product is −5 (equivalently their difference has squared norm70), they cannot share twelve *other* actual eligible Hoffman cocliques at angle eight. Thus they share at most thirteen middles including the two endpoints. This local result is rank-free and does not assume absence of any of the twelve selected shells.

## From the one-Fano projection to an integer signature problem

Write F=P_r∪N_r, W for its 15-point independent blank set, and R for the other 70 points. There are no W–F edges. F is a bipartite 4-regular graph on the two Fano shores; every R point has exactly one neighbor in each shore, and exactly three in W. Each W pair has exactly two common neighbors, necessarily in R. The endpoints are W∪P_r and W∪N_r. Each other eligible Hoffman coclique omits W and takes exactly one F point from each signed shore. Distinct other cocliques meet in one or eight. See [the one-Fano projection](../2026-12-22-rank42-one-fano-rich/README.md) for the earlier derivation and public references.

Select any m=12 alleged common, nonendpoint middle cocliques, without changing their two real source fields. Let h count their multiplicity at each station and e count overlap-one pairs in this selected family. Put z=b+c. Its squared norm is 50, its charge is four, and its coordinate sum is −44. The endpoint angles imply b(W)=c(W)=−6, b(F)=c(F)=−4, and z·r=0. Center a vector of charge a by adding (a/9)·1, obtaining a vector in the 44-dimensional real minus-four eigenspace E, whose projector is Π=(3I−A+J/9)/7. Within E remove the W-station span and r. The Gram of the station projections on W is (3I+J/9)/7 and its inverse is (7/3)(I−J/42). The residual of a centered coclique has squared norm16, with off-diagonal product2 at overlap eight and −5 at overlap one. Its product with the residual z′ of centered z at the specified angles is 8. Before projection the centered z has squared norm 274/9. The square removed by the W span is

    (7/3)[ Σ_W z_x² +(8/9) z(W)+80/27−(z(W)+20/3)²/42 ].

The minimum Σ_W z_x²=12 occurs exactly at twelve −1 and three zero values, since z(W)=−12. Any other integral arrangement adds at least two to this sum of squares. In the minimum case the remaining square is 22; otherwise it is at most 52/3. A sum of m common centered cocliques after removal has product 8m with z′ and square at most 14m+2m², requiring squared norm of z′ at least 64m/(14+2m)>52/3. This forces the minimum W profile, independently of the choice of the twelve cocliques.

Write V for the sum of those coclique residuals minus (4m/11)z′. It is orthogonal to the W span, r and z′. Its squared norm is U=14m−10m²/11−14e, so e=0,1,2. For x∈R let j(x) count neighbors in the twelve negative W points. Let w count R stations with j=0, i.e. with all three zero W parents. Then w=0 or 1 because any two graph vertices have at most two common neighbors, and the R counts at j=0,1,2,3 are (w,6−3w,30+3w,34−w): each zero W vertex has 14 R neighbors and every pair has two common neighbors. Applying the W Gram inverse gives the physical coordinates:

| x | z′_x | V_x |
|---|---|---|
| W | 0 | 0 |
| F | z_x+4/7 | m/7−h_x−(4m/11)z′_x |
| R | z_x+8/7−j(x)/3 | 2m/7−h_x−(4m/11)z′_x |

For example, on R the part of centered z projected onto the W span has value j(x)/3−44/63, and the projected part of each centered coclique has value −4/63. On F these two values are −8/63,5/63. The r components of both are zero.

The value +2 cannot occur in z: subtract its station to get charge three cost 50+23−2(14+8)=29<33. Two −2 sites in z cannot be adjacent: adding their station pair would give charge six cost 50+36+2(−6−6)=62<66. Let n count −2 entries; each −2 or +1 contributes two to Σ z_x(z_x+1)=6, so 0≤n≤3 and the number of positive entries is 3−n. The eigen-equation Az=−4z−8·1 says that a −2 site has neighbor sum zero. Therefore its R height j is at most 3−n; if n=3 it has no neighbor of any nonzero z value. The old raw450-to-negative-star transfer uses no018 and concerns whether the three −2 sites have a common neighbor; it is **not used** in this proof.

## Exact spectral filters and necessary linear equations

Use the site signature (role, j, h, b, c, z). On F set j=0; on W let j=0,1 distinguish the zero and −1 sites. At every site h is integral from 0 to m, and b,c are in {−1,0,1} with sum z. On W h=0. The conditions above remove only mathematically impossible signatures.

Define p_x by projecting Π e_x off W, r, and z′. A station in F or R has respectively k=0 or 3 neighbors in W. For two such stations whose W-neighbor sets overlap in l, the inner product of their W projections is

    Q(k,k′,l) = (7/3) [ (15−9(k+k′)+81l)/63²
                       −(15−9k)(15−9k′)/(63²·42) ].

This follows from the station pairings (1−9A_xw)/63 with W. Thus p_x has squared norm 4/9−Q(k,k,k)−r_x²/14−(z′_x)²/22. Discard a signature only when V_x²>U·||p_x||². At an edge xy between two F/R sites, the cross-entry is

    −8/63−Q(k,k′,l)−r_x r_y/14−z′_x z′_y/22.

If both are F they are on opposite shores, so r_x r_y=−1; otherwise this term is zero. A physical edge has at most one common neighbor. Therefore the checker tests all l=0,…,min(1,k,k′), including some that may not be realizable. Each test requires both the two-station Gram determinant and its augmentation by V to be nonnegative. The latter uses diagonal U for V, and cross-entries V_x,V_y since V is in the residual space. These filters use only necessary positive semidefiniteness, not a claimed residual dimension. W edges do not receive the two-station pruning.

Use a nonnegative real population for every retained site signature and every unordered edge type of retained signatures. Exclude an edge whose two h occupancies sum above m, whose two sites are both positive in b or in c, whose endpoints are both z-doubles, which joins a z-double to another nonzero z when n=3, or whose W incidence is impossible. These are literal adjacency constraints. If the two endpoint signatures are equal, their edge counts twice in a site's incidence equations.

The exact transport equations are the site/shore/height counts; b,c site populations and dot −5; the n doubles; the two signed sums on F and W; the R moments Σ_R jz=−48 and Σ_R jh=48m; the F/R coclique membership sums 2m,20m; Σ h²=8m²+14m−14e; and Σ b h=Σ c h=−8m. The j moments follow by summing the adjacency equations for z and h over the twelve negative W sites. At each signature impose degree 14 and actual neighbor sums for b,c,h equal to −4b−4, −4c−4, 4(m−h). The latter follows because a station outside a Hoffman coclique has four neighbors in it and a member none. Also impose four F neighbors at F, two at R, and the exact split of the three W neighbors at each R signature. No bound on the negative degrees of b or c is imposed.

Run `python verify.py` (standard library only). For each of 24 cases (n,w,e) it regenerates the permitted signatures and the entire transport chart with Fraction operations. Each supplied integer combination of equality rows has coefficientwise nonnegative left side but strictly negative right side. Thus no physical pair can share the twelve selected nonendpoint middles. The optimizer used to discover the combinations is not part of the check.

## Application to the rank-42 palette

In the lone-Fano rank-42 {026,125,230} case write M for its 50 or 51 actual eligible 22-cocliques. There are at least 211 or 238 actual rich 230s respectively (at least 28 middles each). By [the preceding one-Fano result](../2026-12-22-rank42-one-fano-rich/README.md), a rich field has independent positives and endpoint profile (1,1), (8,8), or asymmetric (1,8) up to swapping. There are eight signed residue classes. For the asymmetric profile, reflection along r pairs all fields in the same class with the same middle-coclique count, and select just the member with r angle +7; its pairing at difference norm70 is already forbidden at this fixed orientation.

Inside one residue class and one such profile, any five chosen fields witness a pair with at least fourteen common middles. Indeed pick 28−j nonendpoint middles per field when j is its number of endpoint middles. Integer convexity for five boxes of size 28−j on M−2 cocliques gives more than 10(13−j) pair incidences in all six cases M50/51 and j=0,1,2. Hence some pair shares at least 14−j nonendpoints, and j common endpoints. Differences of these same-residue, fixed-Fano-angle fields have only squared norms 28,42,56,70: they are seven-integral, even and at most 76, and cannot be the unique Fano line since they are perpendicular to it.

If some class has five fields of symmetric (8,8), or five of the asymmetric profile at its selected orientation, the witnessed common pair cannot have norm70 by this proof or the earlier asymmetric sign proof. Otherwise the number of rich fields in these profiles is at most 8·(4+2·4)=96. Thus at least 115 or 142 belong to (1,1), and some one class contains at least 15 of them. On that class join a pair at difference norm70. This graph has no triangles: a triangle would have three mutual ordinary products −5, so the sum of its three charge-two fields would have charge six and squared norm 3·30−6·5=60<66. The elementary Ramsey bound R(3,5)≤15 (from R(3,3)≤6 and recurrence) gives five fields all of whose pairwise differences avoid 70. Applying the preceding five-field argument with j=0 supplies a pair sharing at least fourteen actual middle cocliques.

Therefore the lone-Fano rank-42 palette forces a real same-residue pair with at least fourteen common middles and difference cost **28,42,or56**. No exclusion of the whole palette is claimed. This does not say that all (1,1) pairs avoid cost70, or address the no-Fano case.

The [standard-library replay archive](rank42-fano-d70-twelve.tar.gz) has SHA-256 `c06a1f41b1ff94a562d145d5e6069c27b0b7e0373b87bc1a5191d100cc5534fb`. Its 24 certificates use only exact equality rows and nonnegative population variables; no own-negative degree bound is included or used.
