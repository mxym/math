# Physical 026 payments avoid the leaves of every shore P3

Zhang, Yongxian

Let F be a genuine 026 axis of a hypothetical SRG(99,14,1,2). A payment is a physical root edge on which an ordinary 016 axis and a centered 121 direction yield F at absolute product one. This includes both single- and double-centered edges. **Neither endpoint of a paid edge is the leaf of a three-vertex path component on its own F shore.** In particular a two-edge-per-shore 026 whose two shores both contain a wedge admits no such receipt whatsoever. There is no rank, palette or nativity hypothesis.

## Direct proof at both ends

Orient a paid edge pq with F(p)=f(p)=+1 and F(q)=f(q)=-1. The ordinary 016 f has independent positive and negative shores. In the standard [single-center roles and transfer](../2026-12-28-single121-occupied-dark-026-125-invoice/), write F=b-f with b=(d_p-d_q)/2+w, where d_x=(3I-A)e_x. In order p, q, cap, positive p-tip, negative p-tip, positive q-tip, negative q-tip, positive dark, negative dark, generic, the ten values of b are (2,-2,0,0,-1,1,0,1,-1,0). In fact the endpoint *difference* alone is (2,-2) at p,q. Only the roles adjacent to a site matter in the following argument; all possible generic sites are retained.

Every F-negative neighbor t of q is a negative-sign q-tip with f(t)=+1: among the neighbors of q, the positive-sign q-tips have b=1 and cannot be F-negative, the cap has f=0 because it is adjacent to both roots of this ordinary field (each shore is independent), and p is F-positive. A negative-sign q-tip is adjacent only to q, a positive-sign q-tip, a positive-sign p-tip, a positive dark and generic vertices. Among these, the q-tip and the dark have b=1. At the p-tip b=0 but f cannot be positive since it is adjacent to p. At any generic neighbor b=0 but f cannot be positive since it is adjacent to t. Thus **q is the sole F-negative neighbor of t**. This accounts for sites outside the sixteen-point ordinary field as well. Interchanging the two roots and negating F,f,w gives the identical conclusion at the other end. Explicitly a positive p-tip with f=-1 has only p as an F-positive neighbor: its negative p-tip mate and negative dark have b=-1, its negative q-tip cross mate has f≥0 (adjacent q), and its generic neighbors have f≥0 (adjacent to the ordinary-negative tip). Hence all own-shore neighbors of a paid vertex have own-shore degree exactly one. A P3 leaf has a degree-two neighbor; it cannot pay.

## Joint supply bounds

Retain the [global matching and receipt multiplicities](https://github.com/mxym/math/commit/fe3f805e07053a91b051c5bafc72b1cf3a92837d): for k occupied dark sites, the two shore degrees of the paying endpoints sum to 2+k, with each degree 1 or 2. Write I_k for the number of payments at F of type k, e for internal edges on each shore, W_s for its number of degree-two vertices, and W=W_++W_-. By the [physical 026 wedge decomposition](https://github.com/mxym/math/commit/5ec1ab629018caf82e249ae32e01457f62669d82), only isolates, K2s and P3s occur. Eligible vertices on shore s consist of at most W_s centers and 2(e-2W_s) endpoints of isolated edges; isolates cannot pay. The matching property gives jointly

    I_1+2I_2 ≤ W;
    2I_0+I_1 ≤ 4e−4W;
    I_0+I_1+I_2 ≤ 2e−3 max(W_+,W_-).

Here the middle left side counts all used degree-one endpoints. Each receipt occupies the rectangle of the internal edges incident to its ends; distinct receipts have disjoint rectangles by the [all-center rectangle bound](https://github.com/mxym/math/commit/69ea552f7ee97f32be7eadcc438db428a4963705). Combining these facts with the [two-edge single-dark restriction](https://github.com/mxym/math/commit/5b2d7dc9bcaa8bac821f30259889d6c61dbf825f) and [four-edge ban on occupied-dark receipts](https://github.com/mxym/math/commit/62cb6b8f01b01ff8e6a82171d8f46cef886944d3), compute the following coordinatewise upper triples. Each physical triple lies below a listed triple; attainment is not asserted.

|e|unordered W_+,W_-|upper (I_0,I_1,I_2)|
|---|---|---|
|0|0,0|(0,0,0)|
|1|0,0|(1,0,0)|
|2|0,0|(4,0,0)|
|2|0,1|(0,1,0)|
|2|1,1|(0,0,0)|
|3|0,0|(6,0,0)|
|3|0,1|(2,1,0)|
|3|1,1|(1,2,0), (1,0,1)|
|4|0,0|(8,0,0)|
|4|0,1|(4,0,0)|

Reproduce with `python3 -IB check.py` (standard library). The program independently rebuilds all native aligned product-one role charts (10 empty, 8 single, 5 double), checks at both ends each internal neighbor across all named sites and every untouched role, then enumerates all possible matchings of eligible internal-edge labels with pairwise disjoint rectangles. Pass `--native /path/to/native.py` for a separate checkout. The geometry already proves the leaf exclusion without any enumeration.
