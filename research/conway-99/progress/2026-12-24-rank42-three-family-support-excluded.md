# Rank 42: the complete three-family selected support {026,125,230} is impossible

Zhang, Yongxian

**Corollary.** No hypothetical Conway 99 graph of Seidel rank 42 over F7 can have its selected eligible unit marking support contained in {026,125,230}. This is a complete specified support face, not the exclusion of all rank-42 candidates or of the Conway graph itself.

### Cover both Fano cases and the entire native host inventory

- The [one-Fano exclusion](https://github.com/mxym/math/commit/547a1b8dd24ffea88ab8ef8d6a424a93e0185bd1) closes exactly one eligible Fano line, and cites the two-Fano Hoffman contradiction and the exclusion of three eligible lines. This leaves zero eligible Fano lines.
- In the zero-Fano case the [exact 232/335 ledger](https://github.com/mxym/math/commit/330f5059add90276690ab9015a5e197f86585bcd) covers every candidate with 48≤M≤52 actual eligible Hoffman 22-cocliques.
- The previously published complete inventory exclusions are [M=52](https://github.com/mxym/math/commit/4056c855efaafbe492aa5f8e607942756e3df6e4), [M=51](https://github.com/mxym/math/commit/362da7a9075b3b7e00785453f836887cc93fbfff), [M=50](https://github.com/mxym/math/commit/9f930904a48e49e8d3b1f35c917794275d6b0f81), and [M=49](https://github.com/mxym/math/commit/c79b6f622bd8a114035ac9a486668437c7fab40e).
- The [new M=48 proof](https://github.com/mxym/math/commit/3ec4a0eb6be9860493a91493ede905ea8c78e840) needs no quartet, distinct positive-support size, or condition on t or Y: it contradicts the whole physical high-degree bound T≤816 with the exact ledger bound T≥848.

### Why a support contained in these families enters the signed palette

The [three-family cover](https://github.com/mxym/math/commit/5bcfa6bb2) forces a genuine selected 026 when the support is contained in {026,125,230}. In the no-Fano part, the [universal ledger](https://github.com/mxym/math/commit/70c0343d99b6a8e58b1194e9c23911ccdc17c4bc) gives strictly positive normalized raw populations n125=(W+Y+t−1)/2≥49 and n230=(−6M+3W+Y+5t+275)/4≥65, using W≥99, M≤52 and Y,t≥0. The latter raw fields are signed-unit. To see this, for a charge-a field f put d_p=(3I−A)e_p; then f·d_p=7f(p)+2a and d_p has squared norm 23. For 125, subtracting d_p at f(p)≥2 would give a neutral field of cost ≤16 (no cost16 permitted here; a zero field would have f=d_p, cost23 instead of25). Adding d_p at f(p)≤−2 would give charge2 cost≤24. Costs below22 and 224 are impossible. For 230, subtracting d_p at f(p)≥2 gives charge1 cost≤17. Adding at f(p)=−2 gives charge3 cost33, but the new coordinate p equals +1, impossible because every cost33 charge3 field has all entries zero or −1; a smaller original coordinate drops below the charge3 floor33.

For completeness, charge2 cost24, coordinate sum−22, is impossible: its only possible nonunit profile has one −2 and otherwise nonpositive entries, and adding d_p there gives charge3 cost27. Otherwise it is a unit field with one positive p and 23 negatives. The field equation gives eight negatives in N(p). Each such negative has exactly one negative neighbor (the positive p is adjacent), hence they occupy four whole pairs of the seven-edge matching N(p). Each of the other 15 negatives has no negative neighbor, but needs two common neighbors with p, which must be chosen from the remaining six points in three matching pairs. Each nonmate pair can supply at most one such vertex since it already shares p. There are only C(6,2)−3=12 possibilities. Contradiction.

The square classes in the signature of these three families are fixed, not independent choices: 9t−11a² is respectively 3,4,2 modulo seven for 026,125,230, so their signed palette is 026−/125+/230+. Thus the full-signed-palette inventory calculations cover this support-contained case as well.

The excluded Fano possibilities and the five exhaustive no-Fano host counts exhaust this particular support. All other rank-42 supports remain outside this corollary.
