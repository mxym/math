# Active triangle-difference components are stars, double stars, or smaller: the four-face common-root obstruction

Zhang, Yongxian

Apply to actual 337 receipts on the rank-38 no-raw016/026 face. The local argument needs only the genuine negative-triangle/337 reflection setup without true unit 026 and the native minimum, not any model of a candidate host. Use the [physical axis graph](../2026-12-25-rank38-anticomplete-triangle-axis-graph/README.md) and its [three-representation six-field theorem](../2026-12-25-rank38-native337-three-representation-hexads/README.md). A vertex h has k=1,2,3 actual signed-triangle representations, graph degree binom(k,2), and n_h genuine 337 receipts (all original bins). The number n_C is constant throughout a connected component. An active component means n_C>0; no statement says every structural axis graph component is active.

## Two three-representation axes sharing one physical prism edge

Let h=A_Ti−A_Ui for i=1,2,3, where A denotes the centered triangle field. Write u_i=A_Ti−h/2. The edge indexed by the two representations 1,2 joins h to h′=A_T1−A_T2=u_1−u_2 and has centered 339 image g=−u_1−u_2. Its two equal-image prisms are T1∪U2 and T2∪U1. On h′ the first two representations are A_T1−A_T2 and A_U1−A_U2, with midpoints −g/2±h/2. Suppose h′ too has k=3, with remaining representation h′=A_S−A_V and midpoint v=(A_S+A_V)/2. Write u=u_3 and T=T3, U=U3. Both S and V lie outside the six mother triangles in the h-zero station pool: for instance S is anticomplete to T1,U1 and perfectly matched to T2,U2, hence on sites seeing both T2,U2. Likewise T,U are in the h′-zero pool. This proves u·v=A_T·A_S. All four faces T,U,S,V are distinct and pairwise disjoint: the first two have nonzero h while the last two have zero h. For any choice of a triangle in {T,U} and in {S,V} the centered triangle product equals u·v, since h,h′ are perpendicular, u⊥h′ and v⊥h. Hence there is the same number e of cross edges for all four pairs, and u·v=7−7e, with 0≤e≤3.

Fix one 337 receipt on h. Write its midpoint z; its transported midpoint on h′ is z′=−z+g/2. The first six-field configuration pays the charged g by two endpoints whose deviations from −g/2 are ±t, t=z+u−g/2 (take w=z+u−g). The next pays g by a pair of deviations ±t′, t′=z−v (take −z′−v). Thus

    H=t′−t=g/2−u−v,       H²=42−14e.

Here g²=28, u²=v²=35/2, g·u=g·v=7. In particular H is a genuine integral neutral native difference, including if it is zero (both selected endpoints have the same directed finite residue). No native norm 14, so e≠2. There are four exact *physical* identities:

    H = G_23−A_S = G_13−A_V = G′_2−A_T = G′_1−A_U,

where G_23=−u_2−u and G_13=−u_1−u, and G′_2=−v+g/2+h/2, G′_1=−v+g/2−h/2 are the corresponding other two prism images at h′. All four G's are true signed-unit 339s. The two on the h side have disjoint three-site positive supports: they are two distinct intersections of the three X_i and there is no triple intersection.

## The common-root obstruction eliminates both e=0 and e=1

Assume e=0 or 1. On S, the only positive sites of raw G_23 are those seeing T: the positive triple of G_23 is X_2∩X_3, and S lies in X_2. There are exactly e such sites. By the squared norm of H=G_23−A_S, the raw sum of G_23 on S is e (the product of a centered physical 339 and A_S is 7 times one plus the raw sum). Therefore the remaining 3−e sites of S are zero in G_23, not negative. The same holds on each of the other three faces using its own image. In the raw coordinates H on S equals G_23−N_S: e entries zero and 3−e entries −1. There is no negative double on S and none off S because outside S the values of N_S are 0 or −1. A positive double of H would have to be positive simultaneously in G_23 and G_13, which have disjoint positive supports. Consequently H is **signed unit** with 21−7e positive sites, since H is neutral and has cost 42−14e.

For every one of the four faces F=T,U,S,V, raw G=H+N_F has exactly e positives on F. Its other 3−e positive sites are exactly the H-positive sites outside F *missing* F: every outside site has 0 or 1 neighbor in F, and H is unit. None of the H-positive sites is on F. So at least

    (21−7e)−4(3−e)=9−3e

H-positive sites simultaneously meet all four faces.

Each such site r belongs to the third single-hit group at **both** ends of the edge, not simply to the relevant zero shores. Indeed seeing T and U puts r in X_3. If it also belonged to X_2, it would be a positive of G_23; since it sees S, G_23(r)=H(r)+N_S(r)=1−1=0, impossible. Similarly it cannot belong to X_1 since it sees V. This proves single membership on h; the same argument on h′ uses T and U. In particular it misses all four triangular faces of the two chosen prisms, so the shared raw prism field g is −1 there.

In each of the two splittings of that g the two raw 337 values on r sum to zero. Since H(r)=1 is the difference of one endpoint of each, at least one of these two splittings must have a positive root on r. But in the old single-3 group the **only** possible positives of its g splitting (w,c_3) are the two roots of c_3 (w≤0 throughout that group). Likewise in the new third single group the only possible positives of the other splitting are its two corresponding third-center roots. Thus at most **four** sites can pay. For e=0, nine sites need payment; for e=1, six need payment. Both are impossible. This excludes an actual receipt on either axis in those cases; it does not forbid unused structural axes with such contacts.

## Complete shapes of the active components

Only e=3 is left for a k3–k3 edge in an active component. Then H=0, so the other two images at h are precisely A_S,A_V, both literal. Conversely, if those two images are both literal they supply the missing third representation of h′ because G_23−G_13=u_1−u_2=h′, with anticomplete triangles from their centered product 7. They cannot duplicate either old representation: their positive sites are caps off the six mother faces. The old forbidden rook array rules out three literal images at h. Therefore every active k3 vertex has at most **one** k3 neighbor, necessarily on its unique nonliteral-image edge. The converse just given shows it has such a neighbor whenever exactly two incident images are literal.

All k2 vertices have degree one. It follows that the complete connected list, including leaves, is:

| component | k=1,2,3 population | Σ k | # edges |
|---|---:|---:|---:|
| single vertex | (1,0,0) | 1 | 0 |
| single edge | (0,2,0) | 4 | 1 |
| star | (0,3,1) | 9 | 3 |
| double star | (0,4,2) | 14 | 5 |

Every other putative component, in particular **every cyclic component, even or odd**, has n_C=0. The nonliteral charged payment on the central edge of a double star is the same splitting from either direction, since H=0. This strengthens the previous odd-component upper two to zero; it does not establish that the remaining trees occur.

Write S_j for the sum of n_C on components of the four successive types. Let W=Σ_b binom(t_b,2) count true 337 negative-triangle wedges, and Q the number of four-cycles of the literal 337 reflection graph (not the axis graph). Then the exact [two physical axis identities](../2026-12-25-rank38-anticomplete-triangle-axis-graph/README.md) now become

    W=S1+4S2+9S3+14S4,        Q=S2+3S3+5S4,        14 Q ≤ 5 W.

There is also a stronger paid-stock inequality. Every star has at most one literal incident prism label and hence needs at least two distinct nonliteral g-splittings per receipt. Every double star needs a single shared nonliteral payment per transported receipt. The two inverse axes of one prism pair constitute an edge; if both are active k3, their inverse charges coincide by H=0 and belong to the same double star. Otherwise only one end can pay. The six-field inverse determines the charged receipt uniquely for a given prism pair, splitting and chosen active third representation. Therefore

    2S3+S4 ≤ Σ_(nonliteral prism g, p_g≥2) binom(p_g,2) q_g ≤ 3Σ_g q_g .

Here p_g is actual prism multiplicity and q_g counts physical 337 splittings, not different names for a formal shell. A prism g on this list has three independent positive roots and at most three prisms. For each of the two prism components actually used by a paid splitting, all its six raw sites vanish in both endpoints: the two root pairs lie in the no-hit and the single-third groups, outside those prisms. Among the 60 g-zero sites every vertex contacts exactly one site in each of these two prisms. The 6×6 matrix of physical cell sizes has 12 entries one (the two sites of each prism on a common cap) and 24 entries two (distinct caps): these nonadjacent site pairs from the two prisms have exactly two common neighbors; the shared cap, if present, is the only one not in g-zero. All 12 row and column counts are ten. On each row and column each endpoint is negative on exactly five: the neutral difference of the endpoints vanishes on the prism, on its three internal neighbors of each site, and at its g-positive cap. The remaining ten neighbors contribute signed sum zero. This yields a genuine constrained 5/5 problem for future upper bounds and is not a count of its solutions.

Reproduce arithmetic and signed identities with `python -I verify.py`. A zero-triangle 337 is not counted by W, and these restrictions do not bound that population or exclude rank 38.
