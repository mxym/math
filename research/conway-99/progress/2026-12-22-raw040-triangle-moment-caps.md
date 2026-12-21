# Triangle caps and exact 337 triangle-pair inventory in raw040

Zhang, Yongxian

Use integral charge-zero norm40 fields on an SRG(99,14,1,2), with the station convention \(d_x=3e_x-Ae_x\). A triangle of a sign means that all three entries are the **unit** value of that sign. The bound of three triangles per sign holds for all raw040 fields, without absent families or rank assumptions. The mixed-sign bound uses the terminal support's absence of raw neutral norm26, which follows from absence of signed-unit026 and true121.

## Same-sign triangles

For a negative triangle \(T\) of a raw040 \(u\), \(u+D_T\) has charge three, norm \(40+39-42=37\), and is a genuine337. Its three marked coordinates are zero. Every exterior vertex meets a triangle at most once. Any old negative double stays doubled or worsens, and no old positive triple can be brought down to a unit site. Any old negative outside \(T\) touching \(T\) would become negative double. Thus such a raw040 has no negative doubles, has only unit nonzero values except for \(k\) positive doubles, and every negative triangle is an isolated component of its negative shore. Every positive double meets every negative triangle, and gives one of the two positive sites after adding the triangle stations. In particular \(0\le k\le2\). The sign census is \(20-3k\) positive singles, \(k\) positive doubles, \(20-k\) negative singles, \(59+3k\) zeros.

Two negative triangles are therefore disjoint and anticomplete. For any pair \(T,T'\) the field \(-u-D_{T\cup T'}-\mathbf1\) is genuine337: its charge is three and its norm is \(40+114-84+99-132=37\). A positive single of \(u\) cannot miss both triangles, because it would give a negative double in this 337. Each single triangle misses exactly \(2-k\) old positive singles, as counted by the two positives of \(u+D_T\) after excluding the \(k\) shifted doubles. The two missed sets are disjoint. Every old positive double meets both triangles, and exactly sixteen old positive *sites* meet both (their singles count is \(20-3k-2(2-k)\), to which add \(k\)). The nine cross pairs of triangle vertices have eighteen common-neighbor slots, with no old negative witnesses, so there are exactly two common old-zero witnesses. Equivalently these are the two positives of the reflected 337.

A triangle vertex has exactly two negative neighbors, both on its triangle. The eigenfield row forces weight six from its positive neighbors. Thus the three corners give eighteen positive incidences counted with weight two at a double, and \(18+k\) ordinary incidences to zeros (each positive double meets precisely one corner). If \(m\) negative triangles are present, let \(a_z\) count how many meet zero site \(z\). The exact moments are
\[
 \sum_z a_z=(18+k)m,\quad
 \sum_z\binom{a_z}{2}=2\binom m2,\quad
 \sum_z a_z^2=2m^2+(16+k)m .
\]
Cauchy at \(59+3k\) sites gives \(m\le4\) for each \(k=0,1,2\). At \(m=4\), the first moments are 72, 76, 80 and the displayed second moments 96, 100, 104, respectively. The least squared norms of integer lists of the respective lengths 59, 62, 65 are 98, 104, 110 (balance ones and twos). Thus \(m=4\) is impossible, and \(m\le3\). Negation gives the positive statement.

## Opposite signs on the terminal support

If a raw040 has both signs of triangle, it must be unit: the negative argument forbids negative doubles and the positive one forbids positive doubles. For a positive triangle \(S\) and a negative triangle \(T\), every exterior vertex meets each triangle in at most one point, so the cross graph is a matching. If it has \(e\) edges, \(u+D_T-D_S\) is neutral with squared norm \(-2+14e\). Nonpositivity or the minimum neutral norm rules out \(e<2\); terminal absence of raw026 rules out \(e=2\). Hence all such cross matchings are perfect. Its three cross-edge caps are older zero sites, since each same-sign triangle is an entire same-sign component. No other old zero can meet both triangles: a nonmatched cross pair already has its two common neighbors on the two triangles. Therefore each opposite triangle pair has exactly three common old zeros.

Write \(m,n\) for counts of negative and positive triangles in this field, and \(a_z,b_z\) for their zero incidences. Then \(\sum_z a_zb_z=3mn\). If \((m,n)=(3,2)\), the negative support uses at least \(54-6=48\) old zeros, by the preceding first and binomial moments; the positive support uses exactly \(36-2=34\). In the old 59 zeros their intersection has size at least 23, but the product sum would be 18. This is impossible. The \((3,3)\) case contains a \((3,2)\) subfamily. Thus \(m+n\le4\) on the terminal support; the size-four pairs left are \((3,1),(2,2),(1,3)\). A mixed zero in fact has \(a_z=b_z=1\): if it met two triangles of one sign and one of the other, its edge to the single opposite root would have both of the first two roots as common neighbors, by the cross-pair analysis.

## Exact lifts back to 337

For a genuine337 with two negative triangles, on the terminal support those triangles are disjoint and anticomplete by the [raw458 negative-edge price](2026-12-22-337-raw458-negative-edge-price.md). The reflection
\[
 u=-b-D_{T\cup T'}-\mathbf1
\]
gives raw040 with both marked unit-negative triangles. Conversely, in a raw040 any two negative triangles give exactly this true337 by the already checked inverse. Thus pairs with **marks retained** are in bijection. At a negative triangle of 337, each old positive root meets it exactly once, by the raw234 mass-floor transport and the exterior-triangle codegree rule. The two outward negative edges therefore go to two distinct external vertices. The raw040 has a positive double precisely at a common member of the two outbound two-sets. It has no negative double: the two old positive roots meet both triangles, each old negative off the triangles has new value equal to its number of triangle contacts, and old zeros shift to values from \(-1,0,1\). Hence the raw type \(k\) records the size of the boundary-set intersection. **Disjoint outbound sets are allowed** and give genuine unit040. In that unit040 the first triangle misses exactly the two positive sites supplied by the other triangle's old outbound set, and vice versa. No old-boundary intersection or new cap on \(\theta_b\) follows from this argument.

Per antipodal raw040 pair, the total number of unordered same-sign triangle pairs in both orientations is at most three, including the mixed sign cases above. Thus, if \(G_{040}\) counts both signs of every nonzero neutral raw040, the unconditioned terminal-support price is
\[
 \sum_b\binom{\theta_b}{2}\le \tfrac32G_{040}.
\]
This is a total stock requirement, not a per-337 restriction. Likewise the negative-triangle lift \(u+D_T\) gives a genuine337 with \(T\) zero and with exactly \(k\) positive roots touching \(T\); the remaining \(2-k\) roots are the old positive singles missed by the triangle. Consequently unit040s with the two signs combined price the fully far zero-face flags with multiplicity at most four per antipodal pair.

Finally, a single old negative-triangle reflection \(b_T=-b-D_T-\mathbf1\) remains true337, keeps \(T\) negative, and exchanges the positive pair with the old two outward-negative endpoints. Its other old negative triangles become zero. If two old triangles have the **same** outbound two-set, their reflected fields \(b_T,b_{T'}\) share that positive pair and differ by \(D_{T'}-D_T\), a true unit neutral norm42 on exchange 21. The station difference is native. None of these statements claims that such a pair must occur.

