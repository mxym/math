# Rank 38, last six types: at most 106,543 true 337 markings

Zhang, Yongxian

On the rank-38 six-type face \(\{016,020,125,127,226,337\}\), let \(B_{337}=G_{337}\) count true charge-three, norm-37 unit markings, each in its positive-charge sign. Let \(H=C_{222}\) count actual native Hoffman 22-cocliques. The established \(H\le3\) and four exact certificates give:

| \(H\) | Exact rational upper bound on \(B_{337}\) | Integer bound |
|---:|---:|---:|
| 0 | 1393252020615781494765477859877806212723684 / 13076840397570191321634440631455220191 | 106,543 |
| 1 | 179201276521529506273784711642119168 / 1708066592516631131389172701535 | 104,914 |
| 2 | 2561030093377380777608717823066666 / 24895645082538629016403464647 | 102,870 |
| 3 | 16441901634004355492408454100635102 / 164344551331078910600865014933 | 100,045 |

This improves the [previous 108,381 bound](https://github.com/mxym/math/commit/e7f4e73) by 1,838. Its lower bound is unchanged. No hypothesis on negative triangles of 337, and no existence claim for the surviving integers.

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

## Exact replay

The complementary files are verify.py and Hcaps.json.gz. The latter is 25,916 bytes, SHA-256 0e8579c4cbcc62ee99c66c2b10f21e8ff36bcc9e37f46cb1bc947ce3686f4ade. Follow the same canonical atlas, station-archive and four published input arrays as the previous bracket. The invocation is:

    python3 verify.py reduced138.json.gz station-atlas.tar.gz unres-source convex-source stock-source joint-source

The source arrays can be supplied directly or through their existing public replay archives. No private material is needed. The first three certificates use 49 and the last uses 48 strictly positive rational multipliers. Each also uses 91 signed zero-row multipliers (including the specified \(H-h=0\)), and the constant, checked on all 143 coordinates. The checker uses only Python's standard library.


The four exact endpoint checks were independently reproduced on the canonical public data. Together with the retained lower bound this gives 97,958–106,543.
