# Actual 337 angles to the triple-double companions of independent native 339s

Zhang, Yongxian

Work on the rank-38 last-six face \(\{016,020,125,127,226,337\}\). In particular signed-unit026 and 121 are absent, hence the **raw** neutral norm-26 shell is empty as in the [high native unit042 angle note](2026-12-21-native042-theta0-reflection-matching.md) (the short-shell observation does not use its \(\theta=0\) assumption). None of the results here assumes that any 337 is triangle-free.

Take a native true339 \(g\) with independent positive triple \(P\). Write \(g_c=g+\mathbf1/3,\ e_P=D_P+\mathbf1/3\) and \(y=g-D_P=g_c-e_P\), where \(D_P=\sum_{p\in P}(3I-A)e_p\). By the [triple-double companion theorem](2026-12-21-native339-triple04231/README.md), \(y\) is native neutral042, with exactly three negative doubles at \(P\) and all coordinates of magnitude at most two. At least 71 distinct such directed \(y\)'s are forced by the [native339 census](2026-12-21-last-six-native339-unit-inventory/README.md#integral-hoffman-split-strengthens-the-genuine-bounds-to-80-and-71); when \(H=3\) the bound becomes 79. Neither assertion is a disjoint-inventory bound for their lines.

## A fixed orthogonal pair of normals

The three centered norms satisfy \(\|g_c\|^2=28,\ \|y\|^2=42,\ \|e_P\|^2=70\) (the independent triple gives \(\|D_P\|^2=81\)). Consequently \(g_c\) and \(y\) are orthogonal.

For an actual true337 \(b\), center it by \(b_c=b+\mathbf1/3\), and put \(d=b_c\cdot g_c\). The native angles are multiples of seven. Since \(\|b_c\|^2=26\), Cauchy gives \(|b\cdot y|\le28\) and \(|d|\le21\). The angles \(b\cdot y=\pm28\) make \(b\mp y\) a charge-three field of cost 23, impossible. The angles \(b\cdot y=\pm21\) make \(b\mp y\) an actual raw337 (cost 37, charge three), hence unit with precisely two positive positions. But the three negative doubles of \(y\) would force either three positives of \(b\) (when adding \(y\) in the norm-37 move), or three positives of the new raw337 (when subtracting \(y\)). In either case any departure from those forced coordinate values is already nonunit. Therefore
\[
 |b\cdot y|\le14 .
\]
This bound uses three doubles, not magnitude-three coordinates or the absence of negative triangles.

As in the usual native339 angle argument, \(d=14\) or 21 yields a forbidden neutral difference of cost 26 or 12, while \(d=-21\) yields the recentered partner \(-1-b-g\) of cost 23. So \(d\in\{-14,-7,0,7\}\). In fact
\[
b\cdot y=d-7(b(P)+1).
\]
At \(d=-14\), \(b'=-1-b-g\) is an actual true337, and each site of \(P\) is \(-1\) in both fields (their sum there is \(-2\)). Hence \(b(P)=-3\) and \(b\cdot y=0\). This is a slice restriction, not a positive lower bound on the number of such fields.

## Reusing both orientations of one triple-double companion

Suppose \(y\) and \(-y\) both occur as forward companions of genuine \(J_0\) sources \(g,g'\), with double triples \(P,P'\) of the two signs. Both triples are independent. At every vertex of \(P'\), \(g=2-d_P\) and \(g\) has no positive entry there, so \(d_P\ge2\); symmetrically every vertex of \(P\) has at least two neighbors in \(P'\). There are at most seven edges across: eight would give two vertices with three common neighbors. Thus the double graph is either the alternating induced six-cycle (six edges) or \(K_{3,3}\) minus two independent edges (seven).

If a true337 \(b\) has centered angle \(-14\) to both \(g,g'\), then \(b=-1\) on \(P\cup P'\) and \(b\cdot y=0\). The reflected \(b'=-1-b-g\) also has \(b'\cdot y=0\) by orthogonality. In the seven-edge case, \(S=P\cup P'\) has six negative sites of \(b\) and seven internal edges. Thus \(\|D_S\|^2=198-14\cdot7=100\) and \(b\cdot D_S=-6\). The field \(b+D_S+\mathbf1\) is neutral of cost \(37+100-12-99=26\), excluded in this scope. So the seven-edge case never admits a simultaneous low-angle \(b\).

In the six-edge case, \(P\cup P'\) really is an induced negative six-cycle of \(b\). Its raw040 transfer is
\[
f=b+D_{P\cup P'}+\mathbf1=b+g+g'+\mathbf1,
\]
using \(g+g'=D_P+D_{P'}\). The [unconditional full hexagon inverse](2026-12-21-337-negative-hexagon-exits.md) recovers this cycle from \(f\), and thus \(b\). With \(b''=-1-b-g'\) the two genuine reflected fields satisfy \(f=g'-b'=g-b''\); their respective centered angles to \(g'\) and \(g\) are \(+7\). For completeness, on this face the hexagon actually determines its unordered companion pair, when one exists. Fix one of its two alternating triples, denoted \(P\). For a decomposition \(g+g'=D_C\), each exterior vertex sees at most two cycle sites because both \(g,g'\) are unit and neither is positive outside \(C\). There are 72 external incidences with the cycle, and the total number of common-neighbor slots spent at exterior sites is \(2\binom62-6-6=18\) (subtract its six edges and six internal wedges). Hence there are 18 double-contact sites, 36 single-contact sites, and 39 zero-contact sites. The first and last types have fixed values in \(g\), respectively \(-1,0\); only the 36 singles can vary. If \(g_1\ne g_2\) are two choices in the original native class with positive triple \(P\), their neutral unit difference has norm at most 36 and a multiple of 14, and the native 014 shell is empty. Thus its norm is 28 and \(g_{1,c}\cdot g_{2,c}=14\). But \(g_{2,c}+g'_{2,c}=D_C+\tfrac23\mathbf1\), and \(g_{1,c}\) has product 35 with that sum (both centered norms of its own pair are 28 and the sum has norm 70). This gives \(g_{1,c}\cdot g'_{2,c}=21\), so \(g_1-g'_2\) is a nonzero native neutral of norm 14, again impossible.

Each genuine simultaneous-low-angle flag on an unoriented reused companion therefore injects into a true negative induced hexagon flag and then into a signed raw040. No simultaneous-low-angle flag is asserted to exist.
