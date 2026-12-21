# Empty nonliteral native 339 and \(\theta=0\): at least \(72B\) raw 040s

Zhang, Yongxian

Work graph-wide under no unit026, assume every genuine 337 has triangle-free negative shore, and assume \(L=C339-231-22C222=0\) (no native 339 other than the literal triangle stations and Hoffman positive-double family). Let \(B\) count true positive-charge 337s; neutral raw040s are oriented and both signs are counted. Then
\[
 G040\ge72B .
\]
An actual native Hoffman four-spread with root \(p\) adds \(6B_{+}\) to this, where \(B_+\) counts 337s positive at \(p\): these are the true unit040s of both signs from the [positive-root spread theorem](2026-12-21-native-Hoffman-spread-positive-040-135.md).

## All prisms close, and neither sign shares the opposite triangle flag

For any prism \(W\) (the union of two triangles and their matching edges), \(h=-1-D_W\) is a native true unit339 of squared cost \(99+72-132=39\). Its positives are precisely the three rung caps, since outside values of \(D_W\) are \(-2\) at the caps, \(-1\) at the 60 private contacts and zero elsewhere. If the prism is nongrid, those three caps do not form a triangle (the unique closure test), so \(h\) is neither a literal triangle station nor a Hoffman positive-double. Thus under \(L=0\) all prisms close to grids.

A zero prism in a genuine337 has all three caps negative, by the previously published `2026-12-21-337-zero-prisms-clean.md` involution \(b\mapsto D_W-b\). A zero prism therefore cannot occur here, because all prisms close and the cap triangle would be all negative in \(b\).

Let \(T_-\) and \(T_+\) be the sets of oriented 040s with a triangle of all negative or all positive singles respectively. By the exact one-/two-flag theorem (`2026-12-20-337-raw40-two-flags.md`) each has cardinality \(31B\). They are disjoint: an \(f\) with both flags is unit by applying the negative-flag shape constraint to both signs. From its negative triangle \(T\) pass to \(b=f+D_T\), a genuine337. If the positive triangle \(S\) has fewer than three contacts with \(T\), then \(b|_S\) has respectively three, two, or one positives at 0,1,2 contacts. The first violates the field type; the second gives adjacent positives; the third gives a PZZ triangle forbidden by no026. Three contacts form a matching (each external point meets a triangle at most once), so \(T,S\) form a zero prism in \(b\), already excluded.

## Counting the entire two-sided companion family safely

Let \(A_{10}\) be the ten injective 040 lifts per \(b\) from `2026-12-21-337-040-fourteen-bridge.md`, \(v_x=b-d_p-d_q-d_x\) with \(x\in K=C\sqcup Z_p\sqcup Z_q\), \(C\) the two shared negatives, and \(Z_p,Z_q\) the near-zero decks. Write \(m_b\) for the Zp–Zq edge count, \(n_{2,b}\) for the number of near-zero sites of K-degree two, and \(d_b\) for the indicator that a C-site is internal on a K four-path. The cited note proves that the only possibility to have a positive triangle on a lift is a K-isolate lift, and charges at most \(m_b\) such lifts per source. No lift lies in \(T_-\) because every lift has a negative double. Write \(i_b\) for the number of K isolates. Therefore the two signed lift collections together lose at most \(2\sum_b \min(i_b,m_b)\) to \(T_-\cup T_+\).

A C-lift has one negative double, and a near-zero lift two, and each has as many positive doubles as the K-degree of its mark. The C–C sign collision at degree one is excluded by the cited note. A C–near sign collision can only be a C-lift at degree two and a near-zero lift at degree one, with a C-site internal on a K four-path; it costs at most \(2\sum_b d_b\) in \(|A_{10}\cap(-A_{10})|\), counting both orientations. The remaining near–near collisions require both K-degrees equal two (the double signatures must interchange). Charge them conservatively once to each corresponding near-zero degree-two lift; their total contribution is at most \(\sum_b n_{2,b}\). Thus
\[
 |(A_{10}\cup(-A_{10}))\setminus(T_-\cup T_+)|
 \ge\sum_b (20-2d_b-n_{2,b}-2\min(i_b,m_b)).
\]

For one \(b\) let \(r\) count the K internal sites, \(e\) its edges, \(i\) its isolates, and \(d=d_b\). We have \(n_2\le r-d\) and \(m\le e-2d\) (the two edges incident to an internal C cannot be near–near). The loss in the displayed bracket is at most
\[
 r+d+2\min(i,e-2d).
\]
This is at most 10 using the ten vertices and path sizes at most four, with just one four-path allowed. For \(d=0\) split by \(i\le2,i=3,i=4,i\ge5\): the bounds on \(r\) are \(4,3,2,2\), and in the last case \(e\le3\), giving respective upper bounds \(8,9,10,8\). For \(d=1\) the same four ranges give \(9,10,7,5\): at \(i=3\) the nonisolates split as paths of sizes 4 and 3; at \(i=4\) they split as 4 and 2; for \(i\ge5\) only one four-path and six isolates are possible. Thus the bracket is at least ten. Adding \(62B\) for the disjoint signed flag sets gives \(72B\). The six unit040s per positive-root spread source are clear of both flag sets (both shores are triangle-free) and of the companion union (all companion outputs are nonunits). This proves the additional \(6B_+\) without using the one-positive-double fourth image.

The count does not rule out even the entire \(L=0,\theta=0\) branch; the graph-wide raw040 stock can be far larger than this amount in the available relaxations.
