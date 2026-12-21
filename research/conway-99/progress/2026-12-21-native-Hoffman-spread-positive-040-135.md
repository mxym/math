# Positive-root 337s on a native spread supply four 040s and one extra 135

Zhang, Yongxian

Fix an actual native Hoffman four-spread \(C_1,\ldots,C_4\) through \(p\) in the no-unit026 scope. Let \(B_+\) count actual 337s with \(b(p)=1\), and write \(q\) for the other positive. The earlier spread identity says all four \(b(C_i)=-5\): none can be \(N=12\) because \(p\) lies in each, and thus none is extreme either. Exactly one member \(C\) contains \(q\); it meets the old negative shore in seven, whereas the other members meet it in six.

## Four physical 040 images, including three units

For each member set \(v_i=b-d_p+1_{C_i}\). It is neutral and of squared norm 40: \(b-d_p\) has charge two and norm 34, and \((b-d_p)(C_i)=-5-3=-8\), so the shift has norm \(34+22-16\). On the fixed star of \(p\), the new root is \(-1\), the four old zero neighbors \(Z_p\) are \(+1\), and the ten old negative neighbors are zero. Thus \(p\) is isolated in the new negative shore. Since \(C_i\) is independent and contains \(p\), \(C_i-\{p\}\) is outside its closed neighborhood. The only double possible is \(+2\) at \(q\), precisely for the member \(C\) containing \(q\). The other three outputs are true unit040s.

The three unit images over all positive-at-\(p\) inputs are distinct. Any quartet-member reverse \(b=v_i+d_p-1_{C_i}\) must have its 15 positive sites in \(C_i-\{p\}\) corresponding to the old zeros there (this member misses \(q\)). Two different \(C_i-\{p\}\) are disjoint and the unit output has only 20 positives. Thus the output and fixed \(p\) determine \(C_i\) and \(b\). The nonunit image likewise identifies \(q\) from the sole double, and \(q\) determines the member \(C\).

The positive sites of \(v_i\) lie in \(Z_p\), the old zeros of \(C_i\), and \(\{q\}\). The first set is independent by no026, the second by the coclique property, and \(q\) misses \(Z_p\) because both common neighbors of the old positives are negative. Hence this shore contains no triangles at all, including in the case of the positive double. The negative shore contains just \(p\) and old negative sites (away from its star and off the marked coclique). Thus if the source has triangle-free negatives, both shores of the 040 image are triangle-free.

In global \(\theta=0\), sign reversal gives six distinct oriented triangle-free true040s per \(B_+\), with disjoint signs at \(p\). These are disjoint from every orientation of a triangle-flag 040 and from the nonunit companion outputs in the published [fourteen-bridge count](2026-12-21-337-040-fourteen-bridge.md) (its ten direct outputs have negative doubles and all their sign reversals still have a double). Consequently
\[
 G040\ \ge\ 45 B+6B_+ .
\]
This uses the earlier [45B scope](2026-12-20-337-raw40-two-flags.md), including the published K culls, and gives a distinct stock, not six additional triangle flags. The fourth nonunit image is not needed for this sum.

## The doubly marked image gives a new, distinct 135 source

For the unique member \(C\) containing both old positives, put \(g=d_q-v_C=d_p+d_q-b-1_C\). It has charge one and norm \(40+23-28=35\). The only possible source of new negative doubles would be a positive single of \(v_C\) next to \(q\), but \(q\) misses both \(Z_p\) and all of \(C\). Hence \(g\) is genuine unit135. On \(C\), its two positives are exactly \(p,q\), its 13 negatives are the old zeros of \(C\), and its other seven sites are zero. The 13 negative sites uniquely recover \(C\) within the quartet (two disjoint choices outside \(p\) would need 26 negatives where 23 are available), its second positive in \(C\) recovers \(q\), and the displayed identity recovers \(b\).

In fact the two formulas \(b\leftrightarrow d_p+d_q-b-1_C\) give a general graph-wide bijection for a designated \(C\), under no026: a 337 with \((|P\cap C|,|N\cap C|)=(2,7)\) corresponds to a unit135 with \((2,13)\), taking \(p,q\) to be the two positives in \(C\) in either direction. The inverse has charge three and norm \(50+(35+22-22)-2(18+6)=37\), hence is automatically genuine, and its restriction on \(C\) has exactly the asserted counts.

The new \(p=+1\) images do not collide with the direct 135 images from \(b_0(p)=0\). If such an image is \(b_0+1_D\) for a quartet member \(D\), then \(D=C\) is impossible (the direct image has ten positives and no negatives in \(D\)). If \(D\ne C\), subtracting \(1_D\) changes just \(p\) on \(C\), so \(b_0|_C\) would have one positive and 13 negatives, contrary to the five-type correspondence. With the two earlier site layers this gives, without assuming \(\theta=0\),
\[
 U_{135}(p=+1)\ge B_0+B_+,\qquad U_{135}\ge B+2B_-.
\]

For the new \(p=+1\) images in the triangle-free analysis, the negative shore of \(g\) is exactly
\[
 (C\cap Z_b)\ \cup\ (Z_p\cup Z_q\cup \{\text{two common negative neighbors of }p,q\}).
\]
Indeed the six zero neighbors of \(q\) in \(v_C\), which become negative under \(d_q-v_C\), are the two old common negatives and the four old zeros of \(q\); no neighbor of \(q\) lies in \(C\). The second parenthesized set is the old companion \(K\), a path forest. Any negative triangle of \(g\) uses one old zero of \(C\) and an edge of \(K\), since the old zeros are independent. Edges between a common negative neighbor and a near zero are already capped by the corresponding root and have no cap in \(C\cap Z_b\). Thus only a \(Z_p\)–\(Z_q\) edge can contribute; it must moreover be an isolated edge of \(K\), because the negative triangles of true135 are isolated and all of \(K\) is negative in \(g\). At most four such disjoint cross edges exist. Thus these images have at most four negative triangles, not necessarily zero.

Combining the earlier three-layer \(U_{135}^{(0)}\) supply for \(B_-,B_0\) with these distinct \(B_+\) images, the true population has
\[
 T_{135}\le 6(U_{135}-B-2B_-)+4B_+
\]
in global \(\theta=0\). Together with the 040 inequality this gives the necessary narrow-stock accounting
\[
 G040+6U_{135}\ge 51B+12B_-+2B_+ + T_{135}.
\]
The scalar inventory alone is not a contradiction; the exact pointwise inverse classes are the sharper data.
