# Genuine native 339 inventories on the rank-38 last-six face

Zhang, Yongxian

**Latest bound:** at least 80 actual extra native unit 339s, including 71 with three independent positives. The baseline counts and the stronger integer split are documented below.

Without assuming anything about 337 negative triangles, any native Hoffman block, or absence of nonstation native 123s, on the terminal rank-38 support {016,020,125,127,226,337} we obtain
\[
 J\ge\left\lceil2142534189643/28443572430\right\rceil=76,\qquad
 J_0\ge\left\lceil1861890808289/28443572430\right\rceil=66.
\]
This strengthens the raw lower bound in the [Hoffman inventory companion](../2026-12-21-last-six-native339-Hoffman-prices/README.md); that companion's independent upper bound \(H\le3\) remains in force. Here J counts actual unit, nonliteral original/native 339s of positive charge (not all raw extra 339s), and J0 denotes the subset with three independent positive vertices. These are not counts per extension and not an exclusion of the six-type face. The component J1=J−J0 has one positive edge. Since \(L=J_0+T+E+Q_0\), this also gives the unconditional tradeoff \(L\ge66+T+E\), with Q0 the nonunit two-independent-positive remainder. Both separate inequalities on J are certified; they must not be added.

Without an additional 132T−106E disjoint 042 stock, the primary 140I−6R_u and 236 transport give J≥69 and J0≥60, certified independently in the same replay. The extra variant uses the additional nonunit native-042 inventory of [the native123-two-positive-doubles note](../2026-12-21-last-six-native339-Hoffman-prices/station-source.md) (this is in addition to, and disjoint from, 8316+152T, the Hoffman stocks, the transported true-028 flags, and the 1,906 true canonical triangle differences (using the [all-rank prism cap 839](../2026-12-20-crossing-bound-1641/README.md))). It does not add any 339 triple-double stock. See the geometry companion for all other rows and derivations.

The three nontrivial new exact rows used are:
* \(R\le3(C236-693)-21T-8E-J_1\);
* \(C042\ge140I-6[3(C236-693)-47T-2E-J_1]+2310H+10222+152T\), and optionally plus \(132T-106E\);
* saved integer \(R-26T+6E-2I\ge280\) from the published native028-edge excess greater than 279.43; R=693·atom486 on *oriented fields, unordered positive singleton edges*.

Other rows are the nonnegative physical 138-coordinate station-atlas rows, the terminal-face fixed shape equations supplied in the published six-stock table, the Fano upper bound G014≤4, and the established native137/028 atom420+784 exact equality. The identity \(J_1=T+E-693a_{3803}\) is the genuine positive-edge/false-positive-edge split from the joint unit339-or-actual135 certificate; \(Q=99\operatorname{nonneg}(C,(-4,46,-1))\) is the raw one-negative-double 339 count, not every charge-4 mark.

## Exact reproduction

[Download the replay archive](replay.tar.gz), SHA-256 `091949a917e3ba3b9cf2acad981807b93ea324da630626d80da4bbe321a83234`. An independent run reproduced all four rational identities.

Run:
```text
python3 verify.py /path/to/rank38-135040-transfer-reduced.json.gz /path/to/station-atlas.tar.gz
```
Use the canonical [rank38-five-support-54 station-atlas package](../2026-12-21-rank38-five-support-54/README.md#rebuilding-the-station-chart). Its archive includes stable38.json and the scripts for rebuilding the 138-axis reduced transfer chart. The smaller transfer atlas can instead be obtained from the published recalculation/relocation of that same canonical chart (JSON hash pinned in verify.py; gzip compression metadata is immaterial). The physical-rows.json.gz here is unchanged from rank38-final-six-stock-bounds/sixstock-public; its uncompressed SHA-256 is checked. No numerical LP software, optimizer basis, network access, or arbitrary unspecified choice of plane is needed. The verifier recomputes C236 by single-station orbit summation in the exact canonical 21-axis source, embeds into the 138 physical axes, reconstructs raw/true and geometry rows, enforces nonnegative inequality multipliers and checks the exact identity in every coordinate for all four bounds.


## Joint consequence if there is no native Hoffman block

Adding the now-proved \(L\ge66+T+E\) to the [two physical 042 prices](../2026-12-21-last-six-native339-Hoffman-prices/README.md) gives the stronger conditional bound
\[
 H=0\quad\Longrightarrow\quad L\ge\frac{223415341}{2813574}>79,
 \qquad L\ge80 .
\]
This is a separate 51-row nonnegative and five-row signed 138-coordinate certificate with the branch row \(-H\ge0\). It does not assert that this \(H=0\) branch is impossible. Run \(\texttt{python3 verify-H0.py /path/to/rank38-135040-transfer-reduced.json.gz}\) with [the certificate](H0-certificate.json) adjacent to the verifier and \(\texttt{atom-index.json.gz}\) next to the atlas or supplied as a second path. The identity was replayed exactly with standard-library Python.


## Integral Hoffman split strengthens the genuine bounds to 80 and 71

The physical \(H=C222\) is an integer, so the two branches \(H\le2\) and \(H\ge3\) cover every actual graph. They give the following exact lower certificates, from the same atlas and disjoint stock as above.

| Branch | \(J\), actual extra unit 339s | \(J_0\), independent positive triple |
|---|---:|---:|
| \(H\le2\) | \(23012389811/290422986>79\) | \(4863710044/68746489>70\) |
| \(H\ge3\) | \(6964927007/79971332>87\) | \(101156684/1287769>78\) |

Hence **\(J\ge80\), \(J_0\ge71\), \(L\ge71+T+E\)**, without any restriction on negative triangles. In particular \(L\ge80\), since every actual extra unit field counts in \(L\). These are constraints on the last-six rank-38 face, not on all rank-38 cases. The proved cap \(H\le3\) makes the second branch exactly \(H=3\).

The [standard-library replay archive](replay-Hsplit.tar.gz) has SHA-256 \(\texttt{6e63f2537774e22c0ba5d477baf0ffe4df42e2e0575f0641f54184101b8de4b8}\). Unpack and run \(\texttt{python3 verify-Hsplit.py /path/to/rank38-135040-transfer-reduced.json.gz /path/to/station-atlas.tar.gz}\). The verifier uses the same pinned inputs and physical rows as the first replay and adds the branch row, \(T-E\ge0\) (each native true123 contributes at most one positive edge), and the [published \(G337\ge97150\) floor](../2026-12-21-rank38-last-six-337-high-joint/README.md). All four 138-coordinate identities were replayed independently.
