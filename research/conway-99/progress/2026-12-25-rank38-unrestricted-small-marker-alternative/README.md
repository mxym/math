# All four rank-38 entries: a mixed physical inventory and an inverse for the isolated Fano correction

Zhang, Yongxian

Let n and T count **unoriented, genuine signed-unit** neutral 018 and 026 lines. Let B count actual charge-three 337 fields (do not divide by two), and N count unordered pairs of distinct such fields having the same two positive sites and exchanging at most 18 negative sites. At rank 38, without assuming any pair of families absent, the following hold:

* N + 31n + 2T ≥ 573, and therefore N+n+T ≥ 19.
* If n,T ≤ 1 then B ≥ 75,384 and N ≥ 540; if n,T ≤ 6 then B ≥ 75,221 and N ≥ 377.
* With n=0, irrespective of the 026 or 121 counts, N+2T≥573.
* At **any rank**, the number I7 of isolated exchange-seven edges in these same-positive-pair short graphs is at most 6G121. This is not claimed for *all* exchange-seven pairs with 026 present. Hence at rank 38 one also has 3N+6G121 ≥ 4B−303534, independently of the small-inventory alternatives.

Neither counted object is a four-family slot repeat. These are necessary conditions and exclude none of the four entire entries.

## Exact low-population interfaces

Use the unrestricted 221 coordinates of the [all-rank-38 042 inventory construction](../2026-12-25-rank38-independent-042-whole-entry-bracket/README.md), retaining only the rows that enter the certificates. The two hash-verified numerical parents of the 138-dimensional atlas are the same as in that construction. The kernel is called with no missing shell or selected 020 ceiling, FZ=BZ=False. The option assume10=True is the [proved unrestricted absence of the 016/018 mixed angle 10](../2026-12-24-joint-high38/README.md), not an absent-field assumption. The four-domain-specific 020 lower bound and *all* fourth-entry fan, station, and face equations are deliberately omitted.

In the full underlying moment ledger, a_j counts distinct unoriented 018/018 pairs of absolute angle j; x_j counts actual mixed 016/018 line pairs. If n≤k their sums are bounded by (k−1)n/2 and kD respectively, where D=G016/2. Hence the first inequality also holds when k=0. The true-026 row T−b_3≥0 uses the [rank-free genuine angle-three output](../2026-12-22-angle-three-theorem-121-targets-and-orbit42.md) and [whole-graph uniqueness of the two 016 summands](../2026-12-24-all-016-sidon/README.md). At angle 3 the shorter signed combination is unique up to simultaneous sign. Hence the inverse really counts unoriented T, not raw 026 lines; T=G026/2−4G121 by the classified nonunit transfers. G222≥G014 here is simply the unique-pairing of two different actual Hoffman endpoints per true unoriented Fano; G014 counts both signs. The remaining supplemental stock inputs are the unrestricted [retained 123/neutral price](../2026-12-24-neutral-slots-long-axes-joint-budget.md), the G121 cap, and the unconditional 028/042 counts and nonnegative true edge stock in the first reference. In particular no equation requiring absence of 018 or 026 is given a general interpretation.

| Hypothesis | Objective | Strict rational lower certificate |
|---|---|---:|
| n≤1, T≤1 | B | 26611563968799 / 353014928 |
| n≤6, T≤6 | B | 1890115974153540743523247711 / 25127757096052524080300 |
| n≤19 | B+31n+2T | 1663942660096 / 22063433 |
| n=0 | B+2T | 1663942660096 / 22063433 |

For any P, deleting one endpoint of each short pair leaves an all-long family, of size at most 18 by the [whole-palette proof](https://github.com/mxym/math/commit/90192cc1292fc874d2fc74e13051d9da7da40d02). Consequently N≥B−18×4158=B−74844 everywhere, also when 026 is present and a hat of a 337 is zero. Apply this to each row and round the physical integer objective up. For n≥20 the mixed bound is automatic because 31n≥620. The all-domain unweighted 19 follows because 31(N+n+T) dominates N+31n+2T. No assumption is made that a graph attaining any linear relaxation exists.

## Genuine isolation, without banning 026

At a fixed positive pair P, consider a short edge at exchange seven. By the [rank-independent midpoint identity](../2026-12-20-conway-337-common-pair-midpoint/README.md) it has a true charge-one 121 midpoint c with five positives (one edge and three isolated points). P consists of one of the two endpoints and one of the three isolated points. There are hence six candidates for P for each c. The endpoints of the short edge have the form c−1_J and c−1_K, where J and K are the two actual Hoffman 22-cocliques of the Fano difference. Both contain the three positive sites of c outside P.

Consider two different edges sent to this same (c,P). Their Fanos are different because the two Hoffman endpoints of a Fano recover that entire edge at c. Different Fanos have four different endpoints, hence cross-pairs give different 337 sources. Each cross intersection in their two-by-two Hoffman table contains the same complementary three positives. By the [rank-independent seven-pair theorem](../2026-12-24-fano-blind-intersections-six-135-unit-injection.md), in every row and column one of the intersections has at least four sites: the allowed unordered entries are (1,1),(0,2),(3,6),(6,10),(9,14),(4,5),(7,9). A cross intersection of size h gives an actual same-P pair at exchange 22−h≤18. In particular neither original edge has both endpoints isolated from the rest of that short graph. Therefore at most one **original isolated** exchange-seven edge lies at (c,P), proving I7≤6G121. This argument uses neither an absence hypothesis nor a cap forcing four sites common to all four endpoints.

## Reproduction

Run with Python 3 standard library only:

    python -I verify.py /path/to/atlas-directory /path/to/base.py

The atlas directory holds the two original files atlas.json.gz and unres.json.gz, whose decompressed hashes the pinned base.py checks. Use the unchanged 221-coordinate base.py with git blob 2b5cb49495c2a15f477f313c1927becf56534f7c (same input as the 042 construction). The checker reads four certificates in prices.b64, verifies every coefficient and sign, and does integer rounding separately. It does not run an LP solver.
