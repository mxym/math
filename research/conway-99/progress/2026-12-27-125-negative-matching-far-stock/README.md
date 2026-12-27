# Common negative matchings in genuine 125 families: total-distance and far-pair prices

Zhang, Yongxian

**Scope.** Any hypothetical strongly regular graph with parameters (99,14,1,2), any rank and palette. Distances are **squared** distances. A bound on a pairwise-far subfamily is not a bound on all fields. No graph-existence or branch-closure claim is made.

Write A for the adjacency matrix, 1 for the all-one vector, and define a charge-c integer field by AX=−4X−2c1 (so ΣX=−11c). Each genuine 125 is a signed unit charge-one field of squared norm 25 (seven positive, eighteen negative). A neutral nonzero field has norm squared at least 14 and a charge ±1 field at least 21; see the small-shell minima used, for example, in [two-heavy native angles](../2026-12-26-two-heavy-native-angles/README.md). Let dᵥ=(3I−A)eᵥ; its charge is 1, and the SRG identity A²=12I−A+2J gives dᵤ·dᵥ=21δᵤᵥ+2−7Aᵤᵥ, dᵥ·Y=7Y(v)+2.

## An arbitrary common negative subset

Let Y₁,…,Yₙ be genuine fields; all take value −1 on a fixed set R of r vertices spanning e graph edges. Put S=ΣYᵢ, D=Σᵥ∈R dᵥ and L=Σᵢ<ⱼ ||Yᵢ−Yⱼ||². We have ||S||²=25n²−L. Then T=S+D has charge n+r, squared norm

    ||T||² = 25n²−L−10nr+21r+2r²−14e.

The elementary identity ΣₓT(x)(T(x)+1)=||T||²−11(n+r), with every summand nonnegative for integer T(x), yields

    L ≤ 25n²−11n−10nr+10r+2r²−14e
        − Σᵥ∈R (3−deg_R(v)−n)(4−deg_R(v)−n).

Other known sites can be charged too, using their actual value T(x). In particular an induced matching R with k edges has

    L ≤ (25−2k)n² − (11+10k)n + 8k²−6k.

The proof works for every n≥1 without any exterior counting or independence assumption on the remaining negative graph. For k=2 it gives distances ≤42 for n=2, total ≤116 for n=3. Thus three distinct fields on the same two negative matching edges contain a pair of squared distance at most 38; the maximum size of an all-far (distance ≥40) subfamily is 2.

## Three fixed negative matching edges

For k=3 consider W=T+1. Its charge is n−3 since 1 has charge −9, and

    ||W||²=25n²−82n+123−L.

For n=2 the charge-one floor gives d≤38 (even-valued distances); at d=38 the reverse sign of W lies on the true 121 shell. Indeed any +2 or −2 in a norm-21 charge-one field can be corrected by a station vector: for +2 use X−dᵥ of neutral norm 12, for −2 use X+dᵥ of charge two and norm 20, both impossible; larger magnitudes give even smaller corrected norms. The neutral norm-12 vector cannot be zero by its norm. At n=3 either L=102 and W=0, or L≤88 by the neutral floor. Equality forces, at every exterior vertex x,

    ΣᵢYᵢ(x) = |N(x)∩R|−1.

In particular every common positive outside R must have exactly four neighbors there. Thus, with three fixed negative matching edges, no pair at distance 40 or more exists, and even the weaker three-field budget 102 need not be saturated.

## Genuine small-shell receipts for two fixed negative edges

For k=2 and n=2 take W=Y₁+Y₂+D+1. This has charge −3, sum 33, norm 75−d, and W=1 on R. Consequently d=42 gives a genuine nonnegative 333: its integer excess Σ W(W−1)=0. At d=40 the excess is two (one −1 or one +2, and all remaining entries 0,1).

Suppose additionally that the two edges have a common positive triangle cap p in both fields: p is adjacent to all four elements of R and has value +1 in both. Then W(p)=−1, so d=42 is impossible. In the only far case d=40, W has exactly one negative entry at p, exactly 34 positive entries, and no doubles. This is an actual signed-unit 335 after sign convention. Its negative vertex recovers p without any mark. At p the charge equation gives 10 positive neighbors, and the local graph on its 14 neighbors is a perfect matching. Both chosen edges must be full positive pairs in this matching, of which there are at most five. Thus for a fixed W there are at most ten possible unordered edge pairs R. Fixing W and R recovers Y₁+Y₂=W−1−D **but not necessarily its unordered summands**. Two threshold-40 pairs with this same W,R and distinct unordered decompositions obey ||Y₁−Z₁||²+||Y₁−Z₂||²=40 for the two endpoints of the other pair, so multiplicities have stringent short-distance conditions but are not counted as unique.

For two matching edges and n=3, W has charge −2, squared norm 138−L and value zero on R. Equality L=116 yields a genuine nonnegative 222; its positive support is independent (from the charge relation). These results cover negative matching edges whether or not they have caps; the 335 pointed refinement alone uses the special common cap p.

Run: `python3 verify.py`. The integer replay checks the expanded formulas, correct charges for each shift, all asserted endpoint cases, the seven-link-pair cap limit and the complement-pair identity. The main proof is the elementary identity above, not a numeric relaxation.