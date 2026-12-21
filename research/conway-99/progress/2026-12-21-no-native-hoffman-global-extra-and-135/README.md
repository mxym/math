# Native 339 stock when there is no native Hoffman block; a graph-wide source dichotomy

Zhang, Yongxian

Work on the same rank-38 six-support face {016,020,125,127,226,337}. All quantities are physical graph-wide counts; native means original residue zero, not membership in a varying extension. Write H=C222 for the number of native 22-cocliques, L=C339−231−22H for the native raw339 count after removing literal triangles and positive-double Hoffman marks, and B=G337 for the true337 count (positive-charge convention). No assumption on the negative triangles of any 337 is required.

The independently reusable, exact 138-coordinate inequalities are
\[
 L+ (3480613892/136212141)H ≥ 36442868962/953484987,
\qquad 4000L-B+(13823455446689/136212141)H ≥ 49333314437500/953484987.
\]
In particular, when no native block exists, **L≥39 and 4000L−B≥51,741**. These statements do not assert H=0 and L=0 simultaneously, nor assume any fixed K, any equality T=E=0, or the H range previously proved only for L=0. The two displays themselves allow every H; H=0 is only substituted at the end.

Let F count the distinct genuine unit135s actually obtained as b+1_K with b a true337 and an actual native 22-coclique K avoiding its positives and containing twelve of its negatives. Then, **without assuming any native K exists**,
\[
 F+320L≥10598,quad F+400L≥12182,quad 10F+4000L≥B+1543.
\]
For H≥1 choose one actual K. Its distinct b give distinct outputs, so F≥M_K and all three [fixed-block bounds](../2026-12-21-hoffman-fixed-native-n12-general-extra/README.md) apply. For H=0, F=0 by definition and the present two 138-axis bounds imply all three inequalities. One may replace F by the larger actual U135; no cross-block injectivity is used. In particular F=0 forces L≥34 across the entire face (H=0 itself forces 39). This is a numerical alternative between two specific physical populations, not a contradiction. If all 337 negative shores are triangle-free, each of the F negative shores is also triangle-free since it is a subset of the input negative shore.

## Exact row scope

The original 138-axis station cone, face absences, 41 selected physical recipes and physical normalization follow the [Hoffman inventory](../2026-12-21-native339-empty-Hoffman-four-six/README.md); additional face-valid recipes come from the [six-stock archive](../2026-12-21-rank38-final-six-stock-bounds/README.md). The union actually used is exactly 60 raw atom recipes. We use **only their six-support geometry**, never their optional extra0/L=0 equation. In the archived weights the historic string H0 names the vector H; its coefficient is displayed on the left of both general inequalities. The only constant from the ambient atlas is the usual normalized one. All other equality rows besides H vanish on this face.

The remaining named inequalities used (besides ordinary nonnegative chart inequalities and the 60 geometry rows) are 4−G014≥0, I−790≥0, and D−140I+2R≥0; the exact two-site equality uses atoms 420 and 784. Here T=C123−99 counts native nonstation true123, E=693·atom770 counts their unordered positive edges, I=C028−12T+2E counts oriented native unit028 marks, and R=693·atom486 counts unordered positive-single edges of **all** oriented native raw028 marks. Thus the published [native unit028 lower inventory](../2026-12-21-last-six-native28-unit/README.md) is not a bound on all raw028s. The unconditional two-site equality is
8316 atom420+1386 atom784=196I+1716T−372E (2026-12-21-native137-028-atom420-demand.md).

In detail, put D=99·nonneg(C,(-1,37,-1)), the number of positive-single coordinate flags on all native charge-one cost37 fields. Given an oriented native unit028 f and a site j of its positive 14-shore, d_j−f is a native charge-one cost37 field with its unique +2 at j. Its positive-single sites are exactly the negative positions of f not adjacent to j. There are 10−d_pos(j) of them since the opposite-shore degree is 4+d_pos(j). The field recovers j from its only +2 and then recovers the oriented f. Thus D≥140I−2R_unit where R_unit counts only unit028 positive-shore edges. Because all raw marks count nonnegatively R≥R_unit, hence D−140I+2R≥0 even when T,E,L are positive. No −96T+40E term is assumed. No bound G337≥97150 is used in either final witness. The geometric rows, all Fraction weights and all 138 coefficients of both targets are checked exactly.

## Replay

Run `python3 verify.py PATH/TO/rank38-135040-transfer-reduced.json.gz` from this directory. To audit the selected raw atom recipes against their two released sources add the paths to `2026-12-21-native339-empty-Hoffman-four-six/certificate.json` and `2026-12-21-rank38-final-six-stock-bounds/physical-rows.json.gz` in that order. The first certificate has 61 nonzero equality multipliers and 42 positive inequality weights, the second 59 and 44. The canonical JSON atlas used by this run has uncompressed SHA256 a19e8033e417c81449f0d0143160f105bbb4c768786fd08c27a13b1da6556459; gzip recompression does not change the coordinate check.

The [replay package](hoffman-global-replay.tar.gz) has SHA-256 `f070c125ab5a6897e6a3948249bd5a6b76aeb04396f8e64476bd3f982dede020`. Both identities and the full 60-row provenance comparison were independently replayed after extracting the packages referenced above.
