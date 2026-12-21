# Rank 38, last six types: at most 105,919 true 337 markings

Zhang, Yongxian

On the rank-38 six-type face \(\{016,020,125,127,226,337\}\), let \(B_{337}=G_{337}\) count true charge-three, norm-37 unit markings, each in its positive-charge sign. Let \(H=C_{222}\) count actual native Hoffman 22-cocliques. The established \(H\le3\) and four exact certificates give:

| \(H\) | Exact rational upper bound on \(B_{337}\) | Integer bound |
|---:|---:|---:|
| 0 | 142968393096029846976755330389407 / 1349789193550727136289281529 | 105,919 |
| 1 | 79729431879081745475885024299945794 / 763864145956840170800889387163 | 104,376 |
| 2 | 426972144862187151263559785480183245 / 4169643870375537813139563951189 | 102,400 |
| 3 | 1601404963216667128957492328579957 / 16029579369950901134475005956 | 99,903 |

This improves the [previous 106,543 bound](../2026-12-21-last-six-106543/README.md) by 624, and the [earlier 108,381 bound](https://github.com/mxym/math/commit/e7f4e73) by 2,462. Its lower bound is unchanged. No hypothesis on negative triangles of 337, and no existence claim for the surviving integers.

## The actual 339 triangle budget

Use \((J_0,J_1,Q_0,Q_{\rm adj},T,E,P,D,F,M)\) as in the [native 339 positive-pair transfers](../2026-12-21-native339-three-pair-flags91/README.md). Thus \(J_0,J_1\) count true native 339 with respectively zero or one positive edge, and \(Q=Q_0+Q_{\rm adj}\) is the one-negative-double native 339 count, split by nonadjacent or adjacent positive pair. No zero site meets all three independent positives of a \(J_0\) on this face. Each positive pair has exactly two common sites and its flag type is: \(D\), both negative; \(P\), one zero with a true unit028 path inverse; \(F\), one zero with a failed path inverse; \(M\), both zero. In particular \(F=3J_0-D-P-M\).

Let \(X\) count literal native raw339 graph triangles of values \((+1,0,0)\), with their two zero sites unordered. Translating the atlas label \([T_3,C,(-6,72;1,1,2)]\) by the constant \(-1\) gives \((3,39;0,0,1)\). There are \(231\cdot6\) ordered triangle triples and two orders of the zero sites. Thus \(X=693\,\mathrm{atom3715}\).

For the \(J_0\) class there are four zero neighbors at each positive, so \(12J_0\) positive-to-zero incidences, of which \(2(P+F+2M)\) are shared-zero incidences (a shared zero sees exactly two positives). Every triangle counted by \(X\) uses two of these incidences. A \(P\)-flag contributes no shared incidence to a zero-zero edge in the link: a zero cap on either edge of its three-path would make a negative double in its 028 inverse. An \(F\)-flag contributes exactly one, since a raw028 has at most one negative double. An \(M\)-flag has at most four. Thus its contribution \(X_0\) obeys
\[
2X_0\le12J_0-2(P+F+2M)+F+4M=12J_0-2P-F.
\]
The link is the seven-edge matching on the neighbors of a positive vertex.

At a positive of a true unit339 the zero degree is \(4-2d_P\). Each \(J_1\) has positive degrees \(1,1,0\), so at most \(1+1+2=4\) contributing triangles. For a one-negative-double 339, its negative double sees both positives: adding that site's station yields raw446 with one allowed positive, the pivot itself. At either positive the zero degree is then \(5-2d_P\), so \(Q_0,Q_{\rm adj}\) contribute at most four and two per field respectively. A literal triangle station contributes none (its positives have no zero neighbors), and a single-positive-double Hoffman field has no positive singles. Combining the actual classes gives
\[
12J_0+8J_1+4Q+4Q_0-2X-2P-F\ge0.
\]
This is the row named new.native339.PZZ.

## Reserve one disjoint native 137 for every genuine native 236

Let \(I\) count oriented true native028 vectors, \(T=C_{123}-99\) and \(E\) count the positive-edge flags of those \(T\) true native123 fields. Write \(S_g=C_{236}-693-17T-3J_0-J_1-2Q_0\) for the established genuine native236 count, as in the previous bracket.

If \(h\) is such a genuine 236 and \(A\) is its seven-point positive set with \(e=e(A)\), then \(D_A-2h\) is charge three and has squared norm \(81-14e\): \(\lVert D_A\rVert^2=245-14e\) and \(h\cdot D_A=77\). The charge-three floor is 33, so \(e\le3\). Thus at least one positive \(z\in A\) is isolated in that set. Now \(h-d_z\) is native137 with its only negative double at \(z\) and no positive double. The double recovers \(z\) and \(h\), so one can select any such positive in each \(h\) and count \(S_g\) distinct outputs.

These outputs are disjoint from the \(14I+129T-27E\) native137s with at least one positive double, the \(D\) two-negative-double/no-positive-double flags, and the two \(77H\) families (negative triple; true137 with a positive triangle). Those four previously priced families are mutually disjoint. Consequently
\[
C_{137}-14I-129T+27E-154H-D-S_g\ge0,
\]
the row named new.native137.full236.

The existing \(D\ge2M\) also enters the replay. In the norm42 triple companion \(y=g-D_{P(g)}\), every shared zero of a \(J_0\) makes a distinct \(+2\). There are at most three \(+2\)'s and no two adjacent: subtracting two adjacent positive-double stations from \(y\) gives charge \(-2\), norm \(22\); to make the three old negative doubles nonnegative both new pivots would have to see all three, contrary to the adjacent codegree. Four independent positive doubles would give charge \(-4\), norm 46, with four negative singles after subtracting their marks, contrary to the defect budget 2. The shared-zero counts \((2,1,0)\) are therefore impossible: after shifting the three positive-double stations, the opposite raw339 \(D_{P'}-y\) has three forced positives on \(P'\), but the old positive seeing just one of them would be an extra positive. Hence a two-shared-zero pair forces the profile \((2,0,0)\), paying two \(D\) flags.

## Reuse the native 028 edge ceiling

Here \(R=693\,\mathrm{atom486}\) is the actual count of positive-single edges of raw native028s, with order on the endpoints removed. The [published nonunit-edge accounting](../2026-12-21-last-six-native28-edge/README.md) bounds the contribution from nonunit 028 by \(26T-6E\). Every true unit028 has at most five positive edges: its opposing-shore and zero-site positive degrees sum to \(56+2e\) and \(140-4e\), respectively, where \(e\) is the positive edge count. The SRG positive-pair quota is \(182-e\); the opposite shore consumes at least \(4(56+2e)-10\cdot14\) and the zeros at least \(140-4e-71\), by the convex integer inequalities \(\binom{k}{2}\ge4k-10\) and \(\binom{k}{2}\ge k-1\). Hence \(182-e\ge153+4e\), or \(e\le5\). The added row named old.native028.edge-cap is \(5I+26T-6E-R\ge0\).

## Sharpen the older positive-edge bill on 137

Let \(R_u\) count the true native028 positive edges, with both vector signs included. For each true native028 \(f\), its fourteen negative single pivots \(p\) give distinct marked 137 fields \(f+d_p\), all of which have a unique positive double (at \(p\)). A positive edge \(xy\) of \(f\) survives positively exactly at the negative pivots missing both endpoints. The two opposite degrees are \(4+d_{P(f)}(x)\) and \(4+d_{P(f)}(y)\); their common-neighbor overlap inside the negative shore is one if the unique cap is negative, zero otherwise. An isolated edge with negative cap therefore survives at exactly five pivots. An isolated edge with zero cap, or an edge on a whole \(P_3\), survives at exactly four: the latter has endpoint degrees one and two and, by the [positive-edge transport](../2026-12-21-native028-positive-edge-high-shell-transport/README.md), has negative cap.

The same \(X=693\,\mathrm{atom3715}\) from above counts the native **raw** 028 positive edges with zero cap: on a triangle \(L\), the map \(f=D_L-g\) is involutive between \(g\) of charge three, norm 39 with values \((1,0,0)\), and \(f\) of charge zero, norm 28 with values \((0,1,1)\). The charge and norm follow from \(\lVert D_L\rVert^2=39\) and the station-dot formula; the field stays native. Hence there are at least \(X-(26T-6E)\) such edges among the true 028s. The marked whole paths that transfer to \(J_0\) account for another \(2P\) edges of survival four, disjoint from the zero-cap class. In the preceding bracket's positive-edge bill replace \(5R_u\) by
\[
5R_u-2P-X+26T-6E.
\]
The proof uses each of the established upper substitutions \(R_u\le U\) from the transport bill and \(R_u\le5I\) from the previous section. These give rows new.grid-U and new.grid-I. The separate older \(F\le7T-3E\) also enters: a true123 with no positive edge supplies at most seven failure flags, by its per-root zero-zero link pair count; one with a positive edge supplies at most four by the common-positive-pair witness budget. See the final section of the [91/109 transfer proof](../2026-12-21-native339-three-pair-flags91/README.md).

## Exact replay

The complementary files are verify.py and Hcaps.json.gz. The latter is 26,841 bytes, SHA-256 26ade725bcad5500f1257bc6b036af650b58761ce5fd27d4389fce584ec1798b. Follow the same canonical atlas, station-archive and four published input arrays as the previous bracket. The invocation is:

    python3 verify.py reduced138.json.gz station-atlas.tar.gz unres-source convex-source stock-source joint-source

The source arrays can be supplied directly or through their existing public replay archives. No private material is needed. The first three certificates use 48 strictly positive rational multipliers and 90 signed zero-row multipliers; the last uses 49 and 91 respectively. Each includes its specified \(H-h=0\) row and the constant, checked on all 143 coordinates. The checker uses only Python's standard library.
