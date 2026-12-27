# A one-opposition acute 016 pair at an opposite graph nonedge cannot spend a tight 125

Zhang, Yongxian

Work in the rank-38 fourth entry without genuine 230. Let M be the number of actual unordered pairs of distinct projective 016 lines that, after choosing acute product +1, have just two agreements p,q on opposite shores, with p not adjacent to q, and just one opposing site w. Let A count genuine positive-charge 125 fields, and B(Y) the number of clean-square keys of a genuine 125 as in the [371-support census](../2026-12-27-all-tight125-no-common-key-fano/). Every genuine 125 has B(Y)≥2; call it tight if B(Y)=2, loose otherwise.

**Theorem.** Every one of these M pairs produces a different **loose** 125. Thus
```
M ≤ #{Y : B(Y)≥3} ≤ Σ_Y (B(Y)−2).
```
The left side counts actual line pairs, not labelled roots or choices of presentations. With t_P the number of ordinary 016s whose opposite shores contain the physical nonedge P, the corresponding double-occupancy count may replace this single-opposition bin by loose-source stock, not by all A. This does not imply that every such source keeps three keys after a Fano refund, nor that a whole support is excluded. The theorem here concerns opposite, **nonadjacent** agreement sites, not every acute-one pair.

## The finite screen is exhaustive

Normalize the near difference with its only double positive, write it as f+g, and put Y=d_w−f−g. By [the root-quartet theorem](https://github.com/mxym/math/commit/fecd9c2012b34e482be9dc886303b9e4451e8b48) Y is genuine and w is its unique payable root; w is isolated among its seven positives. Both signed ordinary 016s f,g are positive at w, and f·g=−1. At p,q the signs of f,g are respectively (+,−) and (−,+) after a possible swap. They are actual zero sites of Y, nonadjacent to w: each is positive in one of the two fields. We have assumed p,q are also nonadjacent to each other.

Let N be the six negative Y-neighbors of w, H the remaining twelve Y-negatives, and P its remaining six positives. The eight other neighbors of w have Y=0; call these W. On H the sum f+g is +1, on P and W it is −1, and on N it vanishes. On N both individual signs vanish (neither can be positive next to w); elsewhere the only cancelling overlaps are p,q. Each 016 has eight sites of either sign and has four opposite-shore neighbors of w. Hence H splits as Hf,Hg of size six, P splits as Pf,Pg of size three, and the eight W split as Wf,Wg of size four; the subscripts indicate the source present, positive on H and negative on P,W. Each part of H and each part of P must be independent. The seven plus sites w,Hf and the extra plus site p give the *entire* f-positive shore; similarly for g with Hg,q. Swapping f,g if necessary permits one ordering of the H split, without discarding any pair.

For the new site p, independence forces p to miss Hf and Pg. In g it is negative and has exactly four positive neighbors, all in Hg: the other g-positives w and q are nonadjacent. In f it is positive and hence misses w; its Y-degree equation gives
```
|N(p) ∩ N| = |N(p) ∩ Pf|−2.
```
There are at most three possible Pf sites, so p sees four Hg, either two or three Pf, and respectively zero or one N. The same statement with f,g swapped governs q. The program enumerates every such 25-bit footprint, requiring the remaining degrees and common-neighbor capacities of the full 25-vertex labelled Y support to be nonnegative. If p and q share an old neighbor, both charges are included, and the two new nonneighbors may share at most two old vertices. All these are necessary conditions only.

The ordinary 016 bipartite deck has known 8-by-8 row masks
`53,77,83,106,154,166,169,212`, see [the C8 deck and height theorem](../2026-12-21-mixed-fano016-injects-018/) or [the complete rooted tricolour proof](https://github.com/mxym/math/commit/91da80ad627e1830916fd73d316167417da93b15). On the f shore the four negative stations Pf,q are precisely the four negative sites not adjacent to w. Restrict that deck to these four columns. Taking either shore as the positive side, every possible choice of w, every order of the four columns, and sorting the eight rows accounts for all necessary incidence patterns. Test both f and g against these patterns.

For a named original v≠w the total number of W-neighbors is exactly
```
n(v)=2−[v~w]−|N(v)∩N|.
```
Let f0 be the vector +1 on w,Hf and −1 on Pf. The eigenvector equation Af=−4f forces the number of Wf-neighbors of v to be
```
u(v) = (A f0)(v) + [v~p] − [v~q] + 4 f0(v).
```
Require 0≤u(v)≤n(v). No conjecture about unexamined outside sites enters the final cut: at any *known* old site outside an 016 support, the number of neighbors on its now fully known positive shore is its outside height. Actual outside vertices have height at most two, and the actual height-two exterior is independent. Each last recorded case has two such old, height-two vertices already adjacent in Y's induced support.

## Complete census and reproduction

The sole imported source is the published 371 tight 25-site supports, rebuilt from Git blob `36d9fc1fe4f2713bf93c458bb91b203c7ccee127` of `2026-12-27-all-tight125-no-common-key-fano/verify.cjs`. All 371 are tested, without quotienting the roots or the outer footprints. Only the exact order-free exchange of the two 016s in the H split and sorting rows in a four-column signature are used. Counts:

| Stage | Count |
|---|---:|
| Isolated positive roots in the 371 templates | 1,275 |
| Independent H and P bipartitions | 4,011,840 |
| Bipartitions admitting individual p and q footprints | 265,558 |
| Pairs of footprints surviving the two C8 deck tests | 144 |
| Pairs surviving all actual W-neighbor counts | 8 |
| Surviving exterior-height independence | **0** |

The final eight occur on the zero-based templates 364 (2), 366 (2) and 370 (4); their adjacent height-two witness stations are printed. Run `node verify.cjs`, or pass the path to the pinned source as its first argument. Standard Node only. The short initial stages overcount; the final zero is an exhaustive necessary-condition exclusion, not a random test.