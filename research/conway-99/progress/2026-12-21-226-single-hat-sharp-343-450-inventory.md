# An injective 343/450 price for single-hat 226 fields

Zhang, Yongxian

Let \(Z_1\) count genuine 226 fields with a nonadjacent positive pair and exactly one negative common hat in an SRG(99,14,1,2). These fields inject into a disjoint union of two **genuine, signed-unit** marking inventories:
\[
 Z_1\ \le\ U_{343}^{\mathrm{edge\ type}}+U_{450}^{\mathrm{common\ zero\ type}}.
\]
The 343 type has positive graph \(K_2\sqcup3K_1\); its positive edge has negative triangle cap adjacent to exactly two of the three isolated positives. The 450 type has three independent positives: exactly one of their three pairs has a zero common neighbor (one zero, one negative), and both other pairs have two negative common neighbors. The two edges of the path joining the exceptional pair via its zero common neighbor also have negative triangle caps. No rank bound, missing-shell hypothesis or bound on either output inventory is used. These are not raw 343/450 masses.

Take the standard image \(f=D_{\{p,z,q\}}-u\), the genuine 127 with positive path \(p,z,q\) attached to the single-hat 226 \(u\). Its positive set is exactly this path plus the five independent dark vertices L. Use the [negative forest theorem](2026-12-21-127-positive-p3-negative-linear-forest.md) and its notation. In particular the negative vertices of \(f\) in the \(B_z\) wing are its six u-zero sites; their graph has exactly one edge \(ab\) from the z-neighborhood matching. The cap of this edge is z. Each endpoint has negative degree \(d_L-1\), at most two. They cannot both have \(d_L=3\): they would share an L neighbor in addition to z, although they are adjacent. They both have \(d_L\ge2\). This produces two cases.

## Both endpoints have degree one

For \(g=f+d_a+d_b\), the charge is three and the norm \(27+36-20=43\). Its positive sites are a,b plus p,q and one L. In detail, a,b each touch two L and their two L sets are disjoint (they already share z); p and q miss their entire B_z wing and the sole surviving L misses both marks. The old z turns negative as the common cap. No old negative outside the component can touch the edge, and no external zero can receive two mark contacts because the unique cap was positive. Thus g is genuinely signed-unit, with \(ab\) as its only positive edge. Its cap z is negative and sees exactly two isolated positives p,q, while the remaining isolated L is dark and misses z.

The unique positive edge reads the marks, so \(f=g-d_a-d_b\) and then \(u\) are uniquely recovered. In fact the 343 type described in the statement is an exact inverse characterization: it ensures the marked cap becomes positive, the edge endpoints negative, and two old isolated positives induce the new positive path with the cap. All other coordinates stay unit because the positive edge is an isolated component and its old cap is negative. Its recovered edge lies in the new path center's private zero-hat wing: both marks see that center and miss the endpoint positives, and cannot see the opposite hat, which already shares its two common neighbors with the center. The recovered edge is isolated in the negative shore because any external negative neighbor would have created a negative double in g.

## One endpoint has degree two

Name \(b\) the degree-two endpoint and \(a\) its degree-one B_z mate. Its other negative neighbor \(c\) lies in one A-zero private wing, say \(A_p\): its B_z mate was already used, it has no other inside-wing B_z neighbors, and the negative old hat and two z-caps are isolated. The three vertices \(a,b,c\) form an induced negative path. The L-neighbor sets of \(a,b\) have sizes two and three, disjoint because they already share z, so they partition L.

For \(g=f+D_{\{a,b,c\}}\), the charge is four and the norm \(27+53-30=50\). The positive entries are exactly \(a,c,q\), all +1: the two marked endpoints become positive; q misses all marks; p loses positivity by its contact to c; z receives two contacts and becomes negative; every L is touched by a or b. The three positives are independent, and they already exhaust \(\sum g_x(g_x+1)=50-44=6\). Hence g is signed-unit. In particular c has no other old negative neighbor, since adding the station sum would create a negative double there. This also proves that whenever the B_z edge is not isolated, its full f-negative component is exactly an induced three-path.

The pair \(q,a\) has exactly two common neighbors, one being z, which is negative in g as checked above. The other common neighbor was zero in f: the only positive neighbor of q in f was z, and a's only negative neighbor b misses q. Its contact to a turns that zero negative in g. Both common neighbors of \(q,c\) likewise were zero in f, as c misses z and its only negative neighbor b misses q. They are negative in g. For \(a,c\), one common neighbor is \(b\), which becomes zero. The other cannot have been negative (both old negative endpoints had sole negative neighbor b) and could not have been zero (its two mark contacts would give \(-2\) in g). It was therefore positive in f and becomes negative. Finally the physical caps of the two path edges \(ab,bc\) are external to the marked path, so their two mark contacts and the purity of g force both caps negative in g: an external site of f-value at most zero could not remain unit.

Thus in g the unique positive pair with a zero common neighbor is \(\{a,c\}\), and that zero common neighbor b is unique. Subtracting \(D_{\{a,b,c\}}\) recovers \(f\) without a choice of endpoint order; its positive path, and hence \(u\), is unique. The two output charges differ, so the two injections have disjoint images.

This strengthens the earlier isolated-edge price geometrically, but does not replace a certified upper bound on these graph-wide typed inventories.
