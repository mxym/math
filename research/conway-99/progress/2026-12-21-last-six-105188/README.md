# Rank 38, last six types: at most 105,188 true 337 markings

Zhang, Yongxian

Retain the rank-38 six-type face \(\{016,020,125,127,226,337\}\) and the exact notation and public inputs of the [105,919 bracket](https://github.com/mxym/math/commit/99c2be3). The new four-way upper bound for the whole-graph number \(G_{337}\), with \(H=C_{222}\in\{0,1,2,3\}\), is:

| \(H\) | Exact rational upper bound | Integer upper bound |
|---:|---:|---:|
| 0 | 825475157936293205427759288870267986 / 7847543443564068398557368296579 | 105,188 |
| 1 | 1393784946947026676018224123695470 / 13444509501788452459420773877 | 103,669 |
| 2 | 413608628722835000250826304540 / 4075381277449308574677899 | 101,489 |
| 3 | 987087043369139830097326815938630 / 9977562083465319141897991969 | 98,930 |

The global upper falls by 731, and the previous lower 97,958 is unchanged. No negative-triangle hypothesis on 337 occurs, and these bounds do not settle existence on this face.

## Genuine 236s pay for every isolated positive site

Let \(S_g\) be the genuine native236 count and \(B_0=14I+129T-27E+154H+D\) the sum of the four disjoint native137 pools from the preceding bracket: positive double, the two \(77H\) families, and the \(D\) two-negative-double/no-positive-double pool. Write \(L\) for the number of native137s obtained by subtracting the station \(d_z\) at **each isolated positive** \(z\) of each genuine native236 \(h\). Such an output has exactly one negative double at \(z\) and no positive double. Recovering \(z\) from that double and shifting back recovers \(h\). Therefore the \(L\) literal outputs are distinct and disjoint from all of \(B_0\): the positive-double, negative-triple and two-negative-double pools have different multiplicities, and the \(77H\) positive-triangle pool consists of unit fields. In particular \(L\le C_{137}-B_0\).

Recall \(e(P_h)\le3\): \(D_{P_h}-2h\) has charge three and norm \(81-14e(P_h)\), with floor 33. A positive triangle would instead give \(D_\Delta-h\) in charge one at norm \(39+36-66=9\), impossible. If \(L_3\) is an induced positive three-path, \(b=D_{L_3}-h\) has charge one and norm \(53+36-66=23\); it is \(+1\) at both leaves and zero at the center. In the native 123 shell this is a true unit field (not a site station, and native 014 is absent). In particular no outside \(h\)-positive can neighbor \(L_3\): it would become at most \(-2\) in \(b\). In any larger connected triangle-free positive component one could choose a three-path with such a neighbor. Every positive component of \(h\) is therefore an isolate, isolated edge or whole three-path, and at most one three-path occurs.

For \(h\) let \(i(h)\) count isolated positives, \(g(h)\) count isolated positive edges, and \(a(h)\) count whole positive three-paths. Thus
\[
i(h)=7-2g(h)-3a(h),\qquad 2i(h)+g(h)\ge5.
\]
The last bound also follows directly from \(e(P_h)\le3\): one isolate implies three disjoint edges; two isolates imply a three-path and an isolated edge; at least three isolates suffice.

## The three disjoint bills

Put \(K=693\,\mathrm{atom3660}\), the unordered positive-single edge/negative-cap flags in **raw** native236. Its canonical triple label is \([T_3,C,(-7,91;0,2,2)]\), which shifts to \((2,36;-1,+1,+1)\). As in the preceding bracket, \(P,F,M\) are the actual independent-positive native339 positive-pair flags: true path, failed path, and two shared zeros, respectively.

1. **Negative-capped isolated edges of true236.** At an actual \(P\)-flag on positive pair \(p,q\) with shared zero \(z\), the two three-path edge caps in the 339 \(g\) are negative. In \(g-d_p\) the sites \(q,z\) are positive singles and form a positive edge; its cap was \(g\)-negative and misses \(p\), since otherwise its edge to \(z\) would have the two common neighbors \(p,q\). The cap stays \(-1\). This gives a raw236 flag in \(K\), outside the true236 stock because \(p\) becomes \(-2\). Interchange \(p,q\) for a second flag. For an \(F\)-flag, exactly one of the two path edge caps is zero (otherwise its inverse has two negative doubles), so the other, negative-cap edge gives exactly one such flag. These \(2P+F\) flags are all distinct: the output's unique negative double recovers the removed leaf, the marked positive edge gives the other leaf (old positive) and center (old zero) after shifting back, and the recovered path determines whether the source was \(P\) or \(F\). Thus the true236 good count is at most \(K-2P-F\).

2. **Zero-capped isolated edges of true236.** If \(xy\) has zero cap \(z\), \(f=D_{\{x,y\}}-h\) is native028 with its unique negative double at \(z\), no positive double, and \(x,y\) positive singles. Off the marked triangle every neighbor of \(xy\) sees at most one endpoint, and no old positive touches the isolated edge. Consequently \(b=f+d_z\) is a true native123: \(b(z)=+1\), its two marked neighbors \(x,y\) are zero, and a literal station at \(z\) would have value \(+3\). The marked zero-zero link edge at \(b\)-positive \(z\) recovers \(h=D_{\{x,y,z\}}-b\). Both zeros are **private** to \(z\), because outside the triangle a \(b\)-positive is an old negative missing all three sites. This is disjoint from the published \(F\)-flag use of a zero-zero link edge in a true123, which pairs a private zero and a shared zero. The total such link edges in a true123 with \(e'\) positive edges are at most \(7-e'\): the sum of negative-negative matched pairs over positive links is at most \(1+e'\), the number of negative edges; at an isolated positive the zero-zero minus negative-negative count is one, and at the two possible edge endpoints it is nonpositive after removing the positive neighbor's matching pair. The total bound is \((1+e')+(6-2e')\). Thus true236 isolated zero-cap edges count at most \(7T-E-F\).

3. **Whole positive three-paths of true236.** For \(b=D_{L_3}-h\) above, the zero center has precisely its two path leaves as positive neighbors (outside positive \(b\) sites are old negatives missing all of \(L_3\)). Its two path-edge caps and the other common neighbor of its leaves must be \(b\)-negative: a zero there would create an \(h\)-negative double, and a positive there would give forbidden additional \(b\)-positive edges. The center is a common-positive-pair witness of a true123 and recovers the h-path. Its slot is disjoint from the published \(F\)-source slot, whose path has a zero cap, and from either of the two \(M\)-source slots, whose other common neighbor is a zero. For a true123 with \(e'\) positive edges, the total pair quota is \(30-e'\); its 17 negatives consume at least \(21+4e'\) positive-pair witnesses, by \(d_P=2+d_N\) and \(e_N=1+e'\). The remaining quota is at most \(9-5e'\). Thus \(\sum_h a(h)\le 9T-5E-F-2M\).

The first two bills give \(\sum_h g(h)\le K-2P-2F+7T-E\). Combining with \(L=\sum_h i(h)\) yields the competing exact inequalities
\[
\begin{aligned}
2(C_{137}-B_0)&\ge5S_g-K+2P+2F-7T+E,\\
C_{137}-B_0&\ge7S_g-2K+4P+7F+6M-41T+17E.
\end{aligned}
\]

## Reserve private negative caps separately

In a \(J_0\) source \(g\), let \(p\) be positive and \(z\) a private zero neighbor of \(p\) whose edge cap is negative. The output \(u=g-D_{\{p,z\}}\) has charge one and norm \(39+36-2(13+6)=37\), exactly one negative double (at \(z\)) and no positive double. The latter follows because the other old positives miss \(p,z\), and their unique common neighbor is the negative cap. Shifting \(u+d_z=g-d_p\) recovers a raw236 with exactly one negative double at \(p\); this reads \(p,g\) back and distinguishes the pool from all true236 isolated-site outputs in \(L\). The pool is disjoint from \(B_0\) for the same sign/double reasons as \(L\). Let \(V\) count these distinct private-negative-cap outputs.

The total private positive-to-zero incidences of \(J_0\) are \(12J_0-2(P+F+2M)\). Those not used in \(V\) are matched to zeros in the positive root's link and therefore spent in its \(X_0\) triangles of type \((+1,0,0)\). Each such triangle uses two private-or-shared incidences, and each \(F\) accounts for one shared incidence there, at the failed edge. Hence
\[
V\ge12J_0-2(P+F+2M)-2X_0+F
 \ge6J_0+2D-2M-2X+F
\]
with the old \(X=693\,\mathrm{atom3715}\ge X_0\). Consequently the third physical row is \(C_{137}\ge B_0+S_g+6J_0+2D-2M-2X+F\). A negative right-side contribution to this bound on \(V\) is permitted; it is not interpreted as a negative flag count.

## Exact replay

Use the same published canonical atlas, station archive and four source arrays as the 105,919 bracket. The companion Hcaps.json.gz is 26,978 bytes, SHA-256 2af5fb04ad67d6c8161f8a873d3099af1d8dfb1799fb74de80252e9b4fea8391. Invoke the Python standard-library checker:

    python3 verify.py reduced138.json.gz station-atlas.tar.gz unres-source convex-source stock-source joint-source

Each of the first three exact duals has 48 nonnegative multipliers; the last has 49. Each uses 91 signed zero rows, the exact constant, and 143-coordinate equality. All statements are on the same six-type face and are independent of the negative-triangle count of 337.
