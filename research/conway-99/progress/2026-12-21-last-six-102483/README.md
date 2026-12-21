# Rank 38, terminal six-type face: 102,483 and 100,298

Zhang, Yongxian

The exact terminal six-type support is \(\{016,020,125,127,226,337\}\). Let \(B=G_{337}\) be the graph-wide number of genuine 337 fields and \(H=C_{222}\) the whole-graph native Hoffman coclique count. No restriction on negative triangles in 337 is assumed.

| Fixed \(H\) | Exact upper bound on \(B\) | Integer bound |
|---|---:|---:|
| 0 | \(867520559783729227438527450059480/8465011597686802818786588927\) | 102,483 |
| 1 | \(8278179375058641457977523500440/82535515872904766633171517\) | 100,298 |

The [independent H≤1 proof](https://github.com/mxym/math/commit/a53a2a8e95f771de4353e99949b95f7ecee26249) makes these two rows exhaustive. Neither certificate requires that an endpoint be attained. Exact replay uses the same six published source data files and physical rows as the 105,049 envelope. The two multipliers files are supplied as one gzip JSON array. No optimizer is required.

## Genuine sources behind the three new rows

**True native123 rebate.** The [three-pool proof](true123-edge-rebate.md) gives the extra edge deficit \(597T-107E\) in the positive-double part of the raw native137 stock, already reserved by the previous \(129T-27E\) population subtraction. Here \(T=C_{123}-99\) is the true native123 population and \(E\) its positive-edge count. This is additional to the old \(159T-29E\) deficit, and does not change the allotted population. The old and new rebates together give \(756T-136E\).

**Raw native236 negative-cap budget.** Use the sharper direct \(K/S\) rebate of the [companion negative-cap stock proof](negative-cap-stock.md). In the checker \(K=693a_{3660}\) counts native raw236 positive-single edges with negative cap, \(S=8316a_{2837}\) counts the indicated native raw339 positive-positive/common-zero incidence, and \(R=693a_{486}\) is the actual raw native028 positive-single edge count. The row is
\[
R\le K-S+6J_0+2J_1+4Q_0+26T-9E .
\]
The supplied companion note derives the inequality by recovering each marked edge from the inverse at its unique double and charging the extra triple-zero and shared-zero occurrences to distinct nonunit inverse flags in \(K\). It is valid on the complete terminal six-type face for any \(H\) or 337 triangle profile.

**Genuine native236 isolated-positive saving.** Let \(G=S_g\) be the number of genuine native236 fields and \(n\) the total number of their isolated positive flags. Each gives its own singleton-negative-double native137 in \(Y=C_{137}-14I-129T+27E-154H-D\). If a genuine236 has three positive edges its positive graph is \(3K_2+K_1\), by the previous matching-isolate theorem; every other genuine236 has at least three positive isolates. Therefore at least \((3G-n)/2\) fields have exactly one isolate \(q\).

For such a field \(g\), its positive septet \(P\) has 39 common-neighbor slots, and its 29 negatives receive 62 positive incidences. They consume at least 37 slots by integer convexity, with equality only at \(25\) degrees two and \(4\) degrees three. Equality would make \(w=D_P-2g\) a raw339 with only one positive (at \(q\)), all old negative sites at most singly negative and all other sites nonpositive. Then \(\sum w_i(w_i+1)=6\) forces two negative doubles, impossible: adding the station at one gives raw446 with a new +1 and the other negative double retained or raised in magnitude. Thus at most one P-pair common-neighbor slot is consumed on old zeros.

The positive singles of \(h=g-d_q\) are the six matched old positives and the six old zero neighbors of \(q\). At most one old zero neighbor \(z\) can see another old positive, by the preceding one-slot bound. When this occurs, \(w(z)=-2\) and \(w(q)=+1\). The remaining defect forces one other \(w\)-positive \(r\): a second negative double would make \(w+d_z\) impossible as above. In \(w+d_z\) the marked \(z\) consumes all of the positive allowance, so \(z\) sees both \(q,r\). Its old \(w\)-neighbor sum is two, so all its other neighbors were \(w\)-zeros. In the link of \(q\), \(z\) cannot be paired with another old zero \(v\), which would see just \(q\) (there is only one shared slot) and hence have \(w(v)=-1\). It follows that every old ZZ matching edge at \(q\) is private, i.e. avoids the other old positives at both ends.

If there are \(b\) such private ZZ edges, \(h\) therefore has at most \(3+1+b=4+b\) positive-single edges. Each such ZZ edge gives the previously established separate unit137 flag at its triangle through \(q\); its cap and station reverse recover \(g,q\). These unit outputs do not collide with the \(n\) singleton-negative-double isolate outputs, the separate \(V\) singleton-negative-double/nonunit-inverse stock, or any prior reserved pool. At most \(6(Y-n-V)\) such edge flags are possible. Consequently the extra saving on the isolate population is at least
\[
 3(3G-n)/2-6(Y-n-V)=\frac92(G+n)-6Y+6V .
\]
The checker substitutes previous valid lower bounds for \(n\) and \(V\). This saving and the true123 rebate use disjoint populations.

## Standard-library replay

Take the six exact unres/convex/stock/joint and atlas archives pinned in the publicly archived 105,049 package. Put the attached gzip certificate next to the checker as Hcaps.json.gz, and run:

    python3 verify.py reduced138.json.gz station-atlas.tar.gz unres-source convex-source stock-source joint-source

The signs, normalizations, and all 143 entries of each identity are checked exactly.
