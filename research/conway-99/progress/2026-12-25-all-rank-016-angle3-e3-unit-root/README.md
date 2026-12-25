# Three-edge 026 differences of two 016s cannot pay a nonunit double root

Zhang, Yongxian.

**Theorem.** In an SRG(99,14,1,2), suppose that two actual 016 lines at absolute angle three give a genuine 026 difference with three edges on each shore. Of the two 016 supports, exactly one contains only the negative central common neighbor of the majority pair; the other contains both ambient common neighbors of that pair. In the [double-root tariff](../2026-12-25-all-rank-016-angle3-double-root/README.md) the resulting field must therefore be a genuine **unit 232**. The alternative nonunit field giving a genuine 335 is impossible in this stratum.

In particular the number of e=3 angle-three sources is at most 7U0+3U1, where Uj counts true 232 fields with j positive edges. Conversely every nonunit payment by 335 in the all-rank double-root construction now requires e=1 or e=2, by the [edgeless exclusion](../2026-12-25-all-rank-016-angle3-no-edgeless-026/README.md) and the [four-edge exclusion](../2026-12-25-all-rank-026-four-edge-split-cap/README.md). No e=3 field unrelated to these sources is ruled out, and unit 232 payments at e=3 remain possible as far as this result shows.

**Starting from the literal sites.** In the e=3 stratum, the cited double-root proof shows that exactly two of the common sites are positive leaves u,v of a path with negative center c. The pair u,v always has one or two common neighbors within each signed 016. Both supports cannot contain a second common neighbor: it would be another shared site. If each has internal codegree one, the one-source anchor theorem forces both named triples into exactly orbit (0,3,13) of the canonical C8. Both possible permutations of the two leaves when gluing the decks are tested below. This coverage is for the entire nonunit case and uses no rank constraint.

We reuse the [29-site generator](../2026-12-25-all-rank-016-angle3-no-edgeless-026/joins.cpp) with its e parameter set to three and d=2; its per-side private height sum is therefore 12−4+6=14. The remaining station arithmetic at the 30th vertex is specific to this theorem.

Write D=3I−A and w=D(e_u+e_v)−f−g, with f and g the two normalized 016 fields. All 29 coordinates are fixed, including the four positive units in the nonunit case. Besides c there must be a unique common neighbor h of u,v, necessarily outside the 29. At h, w has its unique −2; w+D e_h is a genuine 335 whose **only** positive entry is h. Thus h must be adjacent to every old +1 entry of w and to no old −1 entry. Its neighbor word on either signed 016 contains both positive leaves, so its height is two and it meets exactly two negative sites there. It cannot touch c since the edge to c would have two triangle caps u,v. The candidate words are consequently contained in the 21·21 choices of two private negatives of each source, plus u,v. The verifier tries every choice and tests the exact forced entries, high independence, and old pair co-degrees. Some cores have two choices: both are tested separately, not identified.

After naming h the other 69 sites must realize identical degree, common-neighbor and source height rows as in the previous theorem, now on 30 sites with 530 equality rows. None can see both u and v. A new site that sees h cannot see either u or v: outside the 29 its coordinate in w is minus its number of such neighbors (and at sites other than h, adding D e_h cannot turn a −1 into a −2). Use these restrictions on single station columns, plus the two 016's exact heights and the rank-free high independence and blind forest. Integer dual prices are checked for every individually admissible exterior column; each is nonnegative but the forced total is negative. The replay does not use a PSD test, a numerical solver, or a rank assumption.

|Leaf identification|29-site assignments|29-site cores after the shared preliminary sieve|Actual 30-site extensions tested|Outer columns priced|
|---|---:|---:|---:|---:|
|0|2839|38|52|38168|
|1|2584|39|39|28644|

All 91 extensions contradict the required exterior histogram. The least integer margins in the two files are 5 and 1.

**Replay:** `python3 -I verify.py` (or append the directory containing the edgeless result's `joins.cpp`). Requires C++17 and Python 3.10+. All temporary inputs and executables are reconstructed, and the exact per-mother certificates are bound to the regenerated ordered boards by SHA-256.
