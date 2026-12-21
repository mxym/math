# A monochromatic native 042 restricts 337 angles and reflection reuse

Zhang, Yongxian

Work on the rank-38 last-six face \(\{016,020,125,127,226,337\}\) in the branch where the negative shore of **every** actual true 337 is triangle-free. In particular 026 and 121 are absent. The neutral raw norm-26 shell is empty: a nonunit coordinate of magnitude two shifts by its station to raw charge \(\pm1\), cost 21, which is true121, and a larger coordinate shifts below the short-shell floor. A unit field would be a forbidden 026. This excludes raw norm 26 even for vectors that arise as differences or sums rather than marked unit fields. The neutral shell below norm 14 is empty as usual.

Use the physical \(d_x=3e_x-Ae_x\) and \(D_T=\sum_{x\in T}d_x\), and write \(b_c=b+\mathbf1/3\) for a centered true337. Let \(y\) be any actual signed-unit native neutral042 with a monochromatic triangle. Write \(s_T(v)=\sum_{i\in T}v_i\). The no026 triangle table and the all-triangle-free branch imply \(s_T(b_c)\in\{-1,0,1\}\) for every actual triangle \(T\). Norms and signs below are physical, not extension averages.

## Native 339 angles and the 042 angle exclusion

Normalize the sign of \(y\) so a chosen monochromatic triangle \(T\) is negative. Then \(g=y+D_T\) is native raw339: \(y\cdot D_T=7s_T(y)=-21\), so its charge is 3 and its norm \(42+39-42=39\); it vanishes on \(T\). Put \(g_c=g+\mathbf1/3\). In the lattice notation of the [native 042 triangle paper](2026-12-21-native042-angles-and-337-no-triangle.md), \(g_c\in7K'^*\) and \(b_c\in K'\). Their inner product \(t\) is a multiple of seven. Since their norms are 28 and 26, respectively, Cauchy allows only the multiples of seven in \([-21,21]\). Values \(+21,+14\) make \(b-g\) a forbidden neutral raw field of norm 12 or 26. Value \(-21\) makes \(-1-b-g\) a charge-three field of cost \(54-42+11=23<33\). Thus
\[
t=\langle b_c,g_c\rangle\in\{-14,-7,0,7\}.
\]
When \(t=-14\), the same partner \(b'=-1-b-g\) has cost \(54-28+11=37\). The raw 337 is always unit, so \(b'\) is a genuine 337. As \(g\) vanishes on \(T\), the sites of \(T\) must have values \(-1,0\) in \(b\) and complementary values in \(b'\). Since both negative shores are triangle-free, the split is one/two negatives in \(b\) and two/one in \(b'\).

Now \(t=b\cdot y+7s_T(b_c)\). The native norm-42 angle \(b\cdot y\) is again a multiple of seven; Cauchy allows at most 28 in absolute value. An angle \(\pm28\) gives a norm-12 centered charge-three shell, below its lower bound (equivalently \(b\mp y\) has raw charge-three cost 23). If \(b\cdot y=+21\), then \(t\ge14\), impossible. If \(b\cdot y=-21\), the only possible value of \(t\) is \(-14\) at \(s_T(b_c)=1\), i.e. \(b(T)=0\). The same partner construction would then make \(T\) all negative in \(b'\), contrary to the split just proved. Hence
\[
\boxed{|b\cdot y|\le14}
\]
for every actual \(b\), whenever \(y\) has any monochromatic triangle. This does not constrain a native unit042 with no such triangle in this way.

## The reflection edges through one unoriented direction form a matching

For a fixed signed \(y\), and each negative monochromatic \(T\), join two actual 337s by the unordered reflection edge \(b'=-1-b-(y+D_T)\) whenever their angle to \(y+D_T\) is \(-14\). There are no loops: the centered fixed point would give \(b_c=-(y+D_T+\mathbf1/3)/2\) of norm 7 rather than 26. A negative \(T\) that contributes at \(b\) has \(b(T)=-1\) or \(-2\) by the split above, hence \(b\cdot y=-14\) or \(-7\), respectively. The other endpoint has the other angle because \((b+b')\cdot y=-(y+D_T)\cdot y=-21\).

Suppose two negative triangles \(T,U\) contribute at the same \(b\). They are disjoint and anticomplete by the [same-shore monochromatic component theorem](2026-12-21-native042-angles-and-337-no-triangle.md). Thus \(D_T\cdot D_U=18\) and \(\|D_T+D_U\|^2=114\). Put \(h=b+y\), of charge three. If \(b\cdot y=-14\) then \(h^2=51\), both \(h(T),h(U)\) are \(-4\), and \(h\cdot D_T=h\cdot D_U=-10\). If \(b\cdot y=-7\), the corresponding values are \(65,-5,-5,-17,-17\). The field \(h+D_T+D_U+\mathbf1\) is neutral; its squared norms in the two cases are
\[
51+114-40-99=26,\qquad 65+114-68-99=12 .
\]
Both are forbidden. Also \(b\) cannot contribute to a flag for each of \(y,-y\), because either oriented incidence requires a strictly negative \(b\cdot y\) in that orientation. This proves that the union of **all** negative-triangle reflection edges of the two signs is a matching for each unoriented line \(\{y,-y\}\), not merely within the leaf flags or a fixed source \(g\). Two distinct triangles can't give an identical edge with the same sign, since \(y+D_T\) is read from the edge endpoints and the triangle station recovers \(T\).

If \(A_j\) counts actual pairs \((b,\{y,-y\})\) with \(y\) having a monochromatic triangle and \(|b\cdot y|=j\), the number of reflected edges summed over such unoriented lines is at most \(\min(A_7,A_{14})\); each edge consumes one of each endpoint type. In particular let \(Q_0,Q_{\rm adj}\) be the two native negative-double-339 classes and let \(N_{-14}(g)\) count the true337s at centered inner product \(-14\) with a fixed such \(g\). The [leaf transport](2026-12-21-native339-double-leaf-042.md) gives at least twelve distinct flagged directions per nonadjacent-positive \(g\), or eighteen per adjacent-positive one. The directed endpoints come in pairs, so
\[
6\sum_{g\in Q_0}N_{-14}(g)
+9\sum_{g\in Q_{\rm adj}}N_{-14}(g)
\ \le\ \min(A_7,A_{14}).
\]
There is no asserted positive lower bound yet on either fixed-\(g\) high-angle population.

For completeness, the pointwise color constraints are sharper at the end angle: when \(b\cdot y=-14\), every positive triangle \(U\) of \(y\) has \(s_U(b_c)=-1\) (compare \(-y+D_U\)), and every negative triangle \(T\) has \(s_T(b_c)\in\{0,1\}\), at most one taking 0. When \(b\cdot y=-7\), every positive triangle has \(s_U(b_c)\le0\), and at most one negative triangle has \(s_T(b_c)=-1\). These are conditional angular restrictions, not a proof that the entire \(\theta=0\) branch is impossible.
