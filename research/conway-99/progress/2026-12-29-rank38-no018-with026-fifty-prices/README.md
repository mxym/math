# Fifty original-coordinate prices for rank 38 with 026 and without 018

Zhang, Yongxian

Let `D,N,T` count unoriented ordinary 016, genuine 018, and genuine 026 axes respectively. Let `B=G337` be the count of actual positive-charge 337 fields; B is **not** divided by two. The rank is that of `27I+J−9A` modulo 7.

**Every rank-38 candidate has D≤141, with no palette assumption.** Additionally, the whole entry N=0, T≥1 satisfies the inequalities below simultaneously:

| Quantity | Earlier no-018 bound | Here, no 018 and with 026 |
|---|---:|---:|
| B | 4,216 | 4,250 |
| B+T | 66,482 | 69,038 |
| B+2T | 85,861 | 90,704 |
| B+3T | — | 91,139 |
| 2B+T | 90,039 | 90,086 |

For example **B≤5,000 forces T≥80,086**, from the last row. Conversely if T=1 then B≥91,136. This bounds a whole entry, not a proof it is empty. No 337-to-026 bijection, symmetry assumption, or independence of the five minima is asserted. The comparison is with the [whole-rank Fano/337 prices](../2026-12-28-rank38-fano55-and-no018-337/).

## The missing parity in the 142 cap

The [uniform site cap](../2026-12-28-rank38-ordinary-016-cap142/) gives m(x)≤23 for the number of ordinary lines through any site. Each has 16 support sites, hence the total is 16D. Choose either sign for each line. Since Af=−4f, its support indicator equals f modulo two and hits the neighborhood of **every** vertex in even cardinality. Modulo two the indicator of U={x:m(x) is even} is **one plus** the sum of all these ordinary support indicators. A1=14·1, so A1_U=0 mod 2 as well. Since 16D is even, the number of odd m(x) is even and |U| is odd. In particular take x in U. Each of the 14 neighbors of x, already adjacent to x, must be adjacent to some other vertex of U; every other vertex covers at most two of the 14. Thus |U|≥8 and by parity at least 9. An even m(x) is at most 22, whence 16D≤99·23−9=2268 and D≤141. This reuses the [parity argument](https://github.com/mxym/math/commit/022ff468) but now the needed 23/site has been proved for **every** marker palette.

## Source rows and the D split

The checked source reconstructs the [published 221-coordinate relaxation](../2026-12-26-rank38-three-stock-whole-rank/). Its unreduced coordinates are used, even when many evaluations are zero on this entry. Here T=L26−4g, with g=G121. N=0 kills every ordinary 018-pair, 016×018 pair and triangle of 018 lines; T≥1 is imposed on the **corrected genuine count**, not on raw L26. The ordinary angle-three pair count is zero by [the full exclusion](https://github.com/mxym/math/commit/eac5d31ca95e2b789fd2dd6a778a86a2e35dd204). Angles 5,6,8 are also absent by the [unconditional angular bounds](https://github.com/mxym/math/commit/29c50edb2e5811d1eacfe81786a0539592470b1a). The Fano endpoint and support rows are those of the [Fano-55 checker](../2026-12-28-rank38-fano55-and-no018-337/), including its convention for its positive-charge counts and its unordered Fano pairs.

The rank-38 [through-edge theorem](https://github.com/mxym/math/commit/1ccd8a47b1f308986300d4cb08c0df466b1c6d88) gives g≤2772−2n for n distinct edges lying in ordinary 016 supports: each such edge has at most one genuine 121 direction (two positive fields), other edges at most two directions. The [integer ordinary star price](https://github.com/mxym/math/commit/cb96f6194e423e2dcc045719d00a2cc0d56165c5) gives g+8D−P≤2772, where P counts three-edge path contacts at absolute product four. The subsequent [all-palette four-contact theorem](../2026-12-28-all-rank-016-four-contacts-must-be-a-square/) shows P=0 even when 026 exists, giving row newActive.

For a small-D edge-union price, each line uses 32 edges between its two independent shores of size 8. Orient two distinct lines arbitrarily. At a common vertex their signed membership is (++),(+−),(−+), or (−−). Each cell has size ≤2 by the [no three same-shore agreements argument](https://github.com/mxym/math/commit/3dad48e52bb529b00a8dea38cf780d18592a1de2). Every overlapping edge must join opposite cells, giving at most 2·2+2·2=8 common edges. For any h actual lines this gives n≥32h−8·binom(h,2) by the elementary two-term union bound. Use h=min(4,lo) if D lies between lo and hi. Only this conservative pair bound is needed.

Intervals 0,1,2,3,4–7,8–15,16–31,32–63,64–95,96–141 exhaust D. Angle counts b_j sum to D(D−1)/2. On a singleton take this equality; on an interval use 2Σb_j≤(lo+hi−1)D−lo·hi from (D−lo)(D−hi)≤0. Each certificate expresses the objective minus its rational bound as a signed sum of equalities and a **positive** sum of inequalities. We round up only after exact equality of every original coefficient including the constant. No numerical optimizer is used by the verifier.

## Reproduction

From this directory in a repository checkout run `python3 -IBu verify.py`. An optional alternative is `python3 -IBu verify.py path/to/atlas.zip path/to/base.py path/to/stock.py` with the three exact published inputs; their digests are checked. Python's standard library suffices. The six base64 shards unpack to SHA-256 `c974dc4026a35a6f39f0f45a41951703c57a06f5df2dd958c93a46ba921fddfb`. Expected final line:

    PASS 50 exact identities on 221 coordinates; 4159 signed/nonnegative terms; integer lower bounds [4250, 69038, 90704, 91139, 90086]
