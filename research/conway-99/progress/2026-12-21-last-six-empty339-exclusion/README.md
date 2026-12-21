# The rank-38 last-six face has nonempty extra native 339 inventory

Zhang, Yongxian

Work on the rank-38 face with selected support contained in \(\{016,020,125,127,226,337\}\) and with the already established last-six lower bound \(G337\ge97150\). Write \(H=C222\) for the actual native Hoffman-coclique count and \(L=C339-231-22H\) for the extra native 339 count (outside the 231 triangle stations and the \(22H\) Hoffman-plus-station fields). Here native means original seven-residue zero. Each neutral count includes both signs and positive charges count the positive-charge fields. **This face cannot have \(L=0\)**, with no condition on the negative triangles of 337.

## Physical stock bound under \(L=0\)

Let \(d_x=3e_x-Ae_x\) and \(D_E=\sum_{x\in E}d_x\). Our charge convention is \(\sum g=-11a\), so \(g\cdot d_x=7g(x)+2a\), and distinct station dot products are \(2-7A_{xy}\).

By [the empty-339 inventory result](../2026-12-21-native339-empty-Hoffman-four-six/README.md), \(L=0\) gives \(H\in\{4,5,6\}\) and \(T=C123-99=0\). Every native raw 028 is then unit: a signed doubled coordinate shifts to a native charge-one cost-23 field, up to sign. That field must be a literal station, so the original is a station difference, whose only possible norms are \(0,42,56\). A coordinate of magnitude at least three shifts below the charge-one short-shell bound. Consequently \(I=C028\) counts oriented true 028s. The [native 028 positive-edge transport](../2026-12-21-native028-positive-edge-high-shell-transport/README.md) rules out positive \(P_3\)'s and zero-capped positive edges on \(L=0\): these produce extra native 339s. A positive triangle is already impossible (subtracting its stations from the neutral 028, with sign reversed, produces charge three and norm \(28+39-42=25<33\)). By sign symmetry each shore induces a matching, and each own-shore edge has its cap on the opposite shore.

Let \(R=\sum_f e(P_f)\), over the oriented native 028s. Precisely \(R=693\,\mathrm{atom486}\) in the published atlas. This atom is the native \((a,t;i,j)=(0,28;1,1)\) bin at a fixed **ordered adjacent pair**, with translated canonical label \((-7,91,2,2)\); there are \(1386\) ordered adjacent vertex pairs and each unoriented positive edge has two orders. Keep the orientation of \(f\); a distinct negative of \(f\) is a separate field.

For each \(i\in N_f,j\in P_f\) with \(ij\) a nonedge, set
\[
y=f+d_i-d_j.
\]
The output is native neutral with norm \(28+42-28=42\). Its pivot values are \(y(i)=+2,\ y(j)=-2\), and its coordinates have absolute value at most two. On \(P_f\), the opposite-shore degrees are \(4+d_{P_f}(x)\), by \(Af=-4f\); hence \(f\) contributes \(196-(56+2e(P_f))=140-2e(P_f)\) flags. The ordered pair \((i,j)\) recovers \(f=y-d_i+d_j\).

At any other \(+2\) coordinate \(u\), the inverse value is \(2+A(i,u)-A(j,u)\) and must be at most \(1\); thus \(u\in P_f\) is adjacent to \(j\) and misses \(i\). At any other \(-2\) coordinate \(v\), similarly \(v\in N_f\) is adjacent to \(i\) and misses \(j\). Shore matching therefore allows at most one \(u\) and one \(v\), and the only possible second inverse uses \((u,v)\): the pairs \((i,v)\) and \((u,j)\) are edges. The second inverse occurs exactly when the two original same-shore edges \(iv\) and \(ju\) are anticomplete. Necessity has just been shown. For sufficiency \(uv\) is a nonedge; the candidate \(y-d_u+d_v\) is native neutral and has norm \(42+42-2(14+14)=28\), by its values at \(u,v\). It is unit by the \(L=0\) result above, and at its pivots the values are \(-1,+1\), so this is a genuine second flag.

If \(D\) is the total number of such anticomplete pairs of opposite matching edges, summed over the oriented \(f\)'s with the positive and negative edges distinguished, each pair yields exactly four source flags having a second inverse, from the two choices of endpoint on each edge. Thus the number of **distinct signed vectors in this old nonunit stock** is
\[
140I-2R-2D. \tag{1}
\]

To bound \(D\), use the native charge-two cost-36 fields. The only nonunit ones on \(L=0\) are the 693 literal adjacent edge stations. In fact \(+2\) at \(x\) gives \(g-d_x\) of charge one and norm 23, hence \(d_z\), and norm 36 forces \(xz\) an edge. A \(-2\) in the absence of \(+2\) gives \(g+d_x\) of charge three and norm 39, with \(+1\) at \(x\) and no positive double (away from the pivot a station only subtracts). It must then be a literal triangle station \(D_T\); \(+1\) at \(x\) means \(x\in T\) and \(g=D_{T\setminus\{x\}}\), again a literal edge, contradicting absence of \(+2\). A value \(\ge3\) or \(\le-3\) shifts by one station to cost \(\le9\) in charge one or \(\le25\) in charge three, respectively, impossible. Conversely every literal adjacent edge station has those two endpoints as its only positive doubles, so the 693 are distinct. Put \(S=C236-693\), the actual number of unit native 236s.

For a marked positive edge \(E\) of \(f\), \(g=D_E-f\) is charge two and cost \(36+28-2\cdot14=36\). It is unit: both endpoints are \(+1\); a third old positive cannot touch either endpoint, and the only exterior site with two contacts is the negative cap. Conversely every positive edge of a unit native 236 \(g\) gives \(f=D_E-g\) of charge zero and \(\|f\|^2=36+36-2(11+11)=28\), hence unit. If a third positive met an endpoint, or the cap were zero or positive, this inverse would have a coordinate \(\le-2\). This proves both that every positive edge of such \(g\) is reversible and that its positive graph is a matching. Besides the two endpoints, the positive sites of \(g\) are exactly the original negative sites anticomplete to \(E\). Its other positive edges are therefore exactly the old negative matching edges anticomplete to \(E\). With \(g\) ranging over the \(S\) genuine native unit236s,
\[
R=\sum_g e(P_g),\qquad D=\sum_g e(P_g)(e(P_g)-1)\le2R,\qquad R\le3S .
\]
Indeed \(g\) has seven positive vertices, hence at most three matching edges. No edge-flag sum is over the nonunit literal edge stations.

By (1), the inherited stock has size at least \(140I-6R\). The [Hoffman 042 stock result](../2026-12-21-native042-Hoffman-disjoint-stocks.md) gives another \(2310H\) neutral signed vectors, disjoint from the inherited stock even without any negative-triangle assumption: its first class has adjacent same-sign doubles and no opposite-sign double nonadjacent to either; the second has no opposed doubles at all. Within both classes all coordinates have magnitude at most two. Finally the \(8316=99\cdot84\) literal \(d_i-d_j\) for ordered nonedges are distinct, with \(+3\) at \(i\) and \(-3\) at \(j\), so are disjoint from both stocks. We have proved
\[
C042\ \ge\ 140I-6R+2310H+8316,\qquad R\le 3(C236-693). \tag{2}
\]
None of the three stocks counted in (2) uses high triangle flags, actual 337 pairs, or an assumption on \(\Theta\).

## Rational contradiction

Using the published [138-axis station atlas](../2026-12-21-rank38-five-support-54/README.md), the accompanying standard-library verifier replays the exact identity that gives
\[
140I-6R+2310H+8316-C042
\ \ge\ \frac{42871797}{2989} \ >\ 0
\quad\text{on the last-six face with }L=0.
\]
It uses 28 nonnegative rows and seven signed terms. Of the nonnegative rows, 23 are unchanged atlas rows, one is the literal rebate \(C236-693\ge0\), and the four others are \(H\ge4\), \(G014\le4\), \(R\le3(C236-693)\), and \(G337\ge97150\). The \(G014\) cap is the original-site Fano-four cap from absence of 024 and 230, and \(G337\) is the actual graph-wide population in [the final-six 337 certificate](../2026-12-21-rank38-last-six-337-high-joint/README.md), not an extension-normalized count. Signed terms are last-six absence rows \(U018,U121,U228,U230=0\), \(L=T=0\), and \(\mathbf o=1\). Only the lower part of the independently established \(4\le H\le6\) is needed. The \(C042,C236\) arguments in the checker are raw sums over the seven and five respective station value bins, as specified in the source. All 138 residuals are exactly zero.

Replay (no optimizer or third-party dependency):
\[
\texttt{python3 verify.py /path/to/rank38-135040-transfer-reduced.json.gz}
\]
Place the atlas's \(\texttt{atom-index.json.gz}\) next to that matrix, or pass a second explicit path. Independent replay on the preserved atlas also returned zero in all 138 coordinates. The replay inputs have respectively SHA256
\(\texttt{e1b9bbe6817d7f35c3af9c06ca3fabb59b397ceffc8d4921c28d6915e58f76a5}\)
and \(\texttt{451e82aa13bba491dbf673dd2af61c13caaa0e658ac9312c3d59cc3fa9cf3431}\).

The two signs in (2) and the strict opposite price are incompatible. Hence the selected last-six rank-38 face necessarily has at least one extra native 339 beyond triangle stations and Hoffman-plus-station fields. **This closes \(L=0\), not the \(L>0\) part of this face and not the Conway 99 problem.**
