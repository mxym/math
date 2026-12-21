# Empty nonliteral native 339 stock: the surviving Hoffman inventory and a spread transfer

Zhang, Yongxian

Work on the rank-38 last-six support {016,020,125,127,226,337}. No condition on the negative triangles of any 337 is imposed. Here "native" means original seven-residue zero, not eligibility in one varying maximal extension or an averaged count. All charge-positive fields count only the positive-charge representative; neutral fields count both signs. Write
\[
 H=C222,\quad L=C339-231-22H.
\]
Exactly 231 native 339s are triangle stations \(D_T\). The other expressly subtracted class is \(d_p-1_C\) for a native 22-coclique \(C\) and a point \(p\in C\). They are exactly the 339s with a \(+2\): the defect \(\|b\|^2+\sum b=6\) leaves no other positive sites, and the row at \(p\) shows every neighbor is negative. Thus \(L\) counts all remaining native 339s (both unit and single-negative-double). Do not interpret \(L=0\) as all raw339s absent.

## Exact inventory under \(L=0\)

Two exact 138-axis identities give
\[
 \frac{43671209}{11683560}\le H\le\frac{673167514}{102566865}
 \quad\Longrightarrow\quad H\in\{4,5,6\}\quad (L=0).
\]
The two certificate rows have respectively 49 and 43 nonnegative terms and 40 and 25 signed equality terms. Both use neither a triangle-free inequality nor a \(\Theta=0\) hypothesis. They are global original-site counts.

Here are the supplementary rows and scopes. Use the canonical final 138-coordinate atlas described in the published [station-atlas package](../2026-12-21-rank38-five-support-54/README.md), and the already certified exact geometric rows from the [six-stock archive](../2026-12-21-rank38-final-six-stock-bounds/README.md) (same face and same normalization; the selected 41 geometry rows are reproduced as raw indexed atom combinations in certificate.json). The absent-family equations are native \(U=0\) at types 018,024,026,121,230 where used. The normalization is \(\mathbf o=1\). The ordinary global bounds used are \(G337\ge97150\) (`2026-12-21-rank38-last-six-337-high-joint/README.md`) and \(G014\le4\) (no 024/230, [original-site Fano-four table](../../unpublished-neighbor-sieve/shared-norm-18/original-site-fano-four.md)). \(C222,C339\) are actual native counts, not multiplied by 344. \(G337\) is the existing graph-wide actual normalization, not a native 337 count.

Set \(T=C123-99\), \(E=693\,\mathrm{atom770}\), \(I=C028-12T+2E\), \(R=693\,\mathrm{atom486}\). Thus \(T\) counts the native nonstation true123s, \(E\) counts their unordered positive edges, \(I\) counts oriented native unit028s and \(R\) counts unordered positive-single edges of all oriented native raw028s. In all these rows the base chart pair counts are per ordered graph edge, so multiply by 693 for an unordered-edge incidence. The identities and shape checks are in `2026-12-21-last-six-native28-unit/README.md` and `2026-12-21-last-six-native28-edge/README.md`. The two-station count used is
\[
 8316\,\mathrm{atom420}+1386\,\mathrm{atom784}
 =196I+1716T-372E;
\]
this is the published `2026-12-21-native137-028-atom420-demand.md` row, with ordered nonedge/edge factors 8316/1386. No scaled or averaged form of this identity is substituted.

The positive-edge transport in `2026-12-21-native028-positive-edge-high-shell-transport/README.md` shows \(L\ge T+E\): each true native123 has \(1+e(P)\) negative edges, and flipping on such an edge gives a native 339 with a unique positive edge and inverse. These images are disjoint from literal triangles and \(+2\)s. Hence \(T=E=0\) when \(L=0\). In particular below the D-rows only claim the stated validity under \(L=0\), which is all the certificate asserts.

Let \(D=99\,\mathrm{nonneg}(C,(-1,37,-1))\) in the atlas, the exact number of positive-single coordinate flags on native charge-one norm-37 fields (apply sign to the raw negative-charge atlas entry). For any oriented unit native028 \(f\), every \(j\) in its 14-positive shore gives \(d_j-f\), a native charge-one norm-37 field with its sole \(+2\) at \(j\). Every input is recovered from the output at this \(+2\). Its positive-single sites are exactly the f-negative sites missing \(j\), so its contribution is \(10-d_{P(f)}(j)\) because \(f\) has opposite-shore degree \(4+d_{P(f)}(j)\) there. Summing over \(j\) gives \(140-2e(P(f))\ge130\). Consequently \(D\ge140I-2R\) and \(D\ge130I\). Since \(T=E=0\), these are exactly the verifier's `tightdouble` and `doublesite` rows including their displayed zero additive terms. This step uses only the unit 028 stock, never an unproved entire raw-stock upper bound.

Run `python3 verify.py PATH/TO/rank38-135040-transfer-reduced.json.gz` with the supplied `certificate.json` adjacent to it; the standard library check recovers both exact target vectors. To replay geometric row provenance independently use the six-stock archive's `geometry.py 016-020-125-127-226-337` and compare its named raw combinations to `certificate.json`. The earlier numerical witness at \(L=0\) was a continuous relaxation, not an existence proof or an integer solution.

## The one-intersection graph and the conditional four-way transfer

Two distinct native \(C_i\) meet in one or eight (their signed difference has squared norm \(44-2|C_i\cap C_j|\) divisible by 14, and native norm 14 is empty). Draw the edge for intersection one. Suppose this graph contains a triangle. For its three cocliques \(C_1,C_2,C_3\), the field \(g=1_{C_1}+1_{C_2}+1_{C_3}-1\) has charge three and norm 39, and is native. If the three pairwise intersection sites are distinct, these are the three positive sites, pairwise independent because any two lie in a common coclique. This is a unit nonliteral native 339, contrary to \(L=0\). Thus all three meet in the same point \(p\); their known unique fourth block completes the far 84 into four independent 21-sets (see `../../unpublished-neighbor-sieve/shared-norm-18/hoffman-bisection.md`). The fourth coclique is native by that completion's exact level-seven addition identity, or directly by subtracting \(d_p\) from \(g\) at its \(+2\).

If there is an additional native coclique \(C\) missing \(p\), it has exactly four neighbors of \(p\), so its 18 other sites in the four far blocks split into two intersections of size eight and two of size one. The latter two original cocliques together with \(C\) would give a one-intersection triangle at three distinct points, forbidden. Thus every additional native coclique contains \(p\), and its four overlaps with the tetrahedron are necessarily \(8,8,8,1\) by summing the 21 far contacts. This does not force the one-intersection graph to contain a triangle.

Now fix any actual charge-three 337 \(b\) and one actual native completing quartet through \(p\). (This part no longer requires \(L=0\) once the quartet exists.) For a native \(C_i\) the allowed intersections \((|P_b\cap C_i|,|N_b\cap C_i|)\) are \((0,5),(0,12),(1,6),(2,7),(2,0)\) by the prior `2026-12-21-native-hoffman-337-to-135-fives.md`. Their \(b(C_i)\) values are respectively \(-5,-12,-5,-5,2\). Let \(n_{12}\) and \(n_{\rm ext}\) count the second and fifth cases across the four members. On physical coordinates
\[
 \sum_i 1_{C_i}=1+d_p,\qquad \sum_i b(C_i)=7b(p)-27.
\]
It follows that \(n_{12}-n_{\rm ext}=1-b(p)\). Moreover \(n_{12}\le2\): for three such members \(S_1,S_2,S_3\), the field \(v=-b-\sum_i1_{S_i}\) has charge \(3\) and squared norm \(37+66+6-72=37\), yet \(v(p)=-3-b(p)\le-2\), impossible for a raw337, which is always unit. Thus the quartet supplies at least two (exactly two) \(N=12\) flags when \(b(p)=-1\), at least one when \(b(p)=0\), and none is forced when \(b(p)=1\). Each is the genuine unit135 transfer \(b+1_C\). This is a per-mark physical forcing condition, not a uniform-cover assumption and not a graph exclusion.

