# All actual angular payments to a fixed 026 form a matching

Zhang, Yongxian

In a hypothetical SRG(99,14,1,2), fix an unoriented genuine 026 axis F. Mark each physical edge on which a genuine ordinary 016 and a centered 121 direction pay F at absolute centered product one. **The marked edges are a matching.** Each edge already pays at most once; now no two of them have a common endpoint, even an endpoint of internal shore degree two. This applies to all ranks and palettes and to both single- and double-centered physical edges. We do not assume the other ends of two allegedly marked edges carry the same 121 direction.

Let e denote the common number of internal edges on one shore, W₊ and W₋ the numbers of degree-two vertices on the two shores, W=W₊+W₋, and Iₖ the number of receipts at F with k occupied darks. Consequently

    I₁ + 2I₂ ≤ W,       I₀ + I₁ + I₂ ≤ 2e − max(W₊, W₋).

In particular a two-wedge axis carrying a double-dark ticket cannot pay a single-dark ticket at all. Summed over all axes, the occupied-dark count I₁+2I₂ is bounded by the actual total wedge count, half the old two-wedge-capacity bound. Use these jointly with the [rectangle and endpoint inequalities](https://github.com/mxym/math/commit/69ea552f7ee97f32be7eadcc438db428a4963705). This is a supply bound for actual marked incidences, not an exclusion of the graph.

## Proof

Choose a site p incident to two supposedly paid edges. The earlier [all-center edge inverse and degree bound](https://github.com/mxym/math/commit/69ea552f7ee97f32be7eadcc438db428a4963705) prove (i) there is at most one receipt on a given edge, (ii) an isolated shore site pays none and internal degree-one sites pay at most once, and (iii) both shore degrees are at most two. Thus the edges at p must have two distinct other ends q,q′, and p has internal degree two. Orient F so F(p)=+1. Each paid source can then be normalized to its ordinary positive at p and to centered product +1. In each instance the other end is negative for F and for the ordinary field. Their underlying ordinary axes are distinct: the orientation has F·f=−8, and F+f has its only double coordinates at the two physical endpoints, so a single ordinary axis paired with F cannot give different edges.

Write f for the ordinary source on pq, g for that on pq′. In the notation of the [original ordinary nucleus and 121 geometry](../2026-12-28-single121-occupied-dark-026-125-invoice/), the transfer on pq is F=(d_p−d_q)/2+w−f. At p let a,b be its two F-positive neighbors. Both are ordinary-negative positive-sign p-wing tips of f, and they are nonadjacent. The same holds in the second source. The literal native charts for a degree-two arm give these two further facts:

1. Besides p, the two leaves a,b have a second common neighbor s **in the ordinary nucleus**, positive for the ordinary field, negative for F, and generic relative to the paying center. By physical codegree two this is the same s in both sources. Hence f and g agree positively at p,s.
2. Every F-negative neighbor t of q is an ordinary-positive, negative-sign exclusive q-wing tip; there is at least one. In particular t≠s, since s is generic. The only F-negative native neighbor of p is the root q itself.

Here and below distinct roles describe actual sites, not just candidate lexical signatures. Completeness of these small facts is checked below, including both ends of a double-dark receipt. Any zero-dark receipt has two degree-one endpoints, so it does not appear in the degree-two argument.

In the second, q′-rooted source, q is adjacent to p and F(q)=−1, but cannot lie in the ordinary g nucleus by fact 2 since q≠q′. It cannot be the common cap (transfer value zero there). On a p-tip outside g the root difference is −1/2, so q is a **negative-sign p-wing tip** of this second center. Every F-negative neighbor of such a tip is an ordinary-positive generic site of g. Indeed it can meet p, one positive-sign mate on the p-wing, one positive-sign cross mate on the q′-wing, a positive dark and generic sites. At the p-wing mate the transfer is 0−g≥0 since any nonzero ordinary value there is negative. At the q′-wing cross mate it is 1−g≥0. At a positive dark it is 1−g≥0 whether occupied or not, and F(p)=1. At a generic site F=−g. These are all possible neighbor roles. Consequently the point t selected in fact 2 is positive also for g. Thus f and g have three common positive stations p,s,t.

For distinct ordinary 016 axes the [rank-free angle-six/large-angle bound](../2026-12-26-all-rank-016-angle-six-exclusion) and [angle-five exclusion](https://github.com/mxym/math/commit/c02386c65cdcf0f55eaad5355dbf1e7095578513) bound their absolute product by four. Three common positive sites are impossible: on that independent triple U the integral vector f+g−Σᵢ∈U dᵢ has sum 33, value −1 on U, and squared norm 29+2(f·g), which must be at least 39 by summing n(n−1). The resulting contradiction proves the matching assertion.

## Small chart audit and the new joint upper table

Run `python3 -IB check.py` from this directory. The checker imports the [published generator](../2026-12-28-single121-occupied-dark-026-125-invoice/native.py) and literally rebuilds the four root-edge orbits of the 16-site ordinary C8-deck. A nonzero ordinary value on a dark must agree with the center because the transfer is unit. Retaining all aligned charts gives 10 with no dark, 8 with one dark and 5 with two darks. For every chart test **both endpoints as p**, swapping wings, negating the ordinary and centered signs, and recomputing F when necessary. There are 8 degree-two arms from the one-dark charts and 10 from the two-dark ones; even the nonadjacent double-dark candidates are retained. For every arm the two marked leaves and their second common site are computed in the literal ordinary graph; their signs/roles, the q-neighbor types, and the possible neighbor roles of a hypothetical outside negative p-tip are all checked. The proof uses no extrapolation from samples. Use `--native /path/to/native.py` for an alternate checkout.

Summing matching capacities over the degree-two sites gives I₁+2I₂≤W since the two endpoint degrees sum to 2+k. Each shore has 2e−Wₛ nonisolates, giving the total cap above. The following are the nondominated coordinatewise upper triples from abstract matching, one-payment-per-internal-edge-rectangle and the published [two-edge one-dark shape restriction](https://github.com/mxym/math/commit/5b2d7dc9bcaa8bac821f30259889d6c61dbf825f); each true (I₀,I₁,I₂) is bounded by one listed triple. For e=4 only zero-dark receipts can occur and the degree-one capacity suffices. An upper triple is not claimed to be attained.

| e | {W₊,W₋} | upper triples |
|---|---|---|
|0|0,0|(0,0,0)|
|1|0,0|(1,0,0)|
|2|0,0|(4,0,0)|
|2|0,1|(2,1,0)|
|2|1,1|(2,0,0)|
|3|0,0|(6,0,0)|
|3|0,1|(4,1,0)|
|3|1,1|(3,2,0), (4,0,1)|
|4|0,0|(8,0,0)|
|4|0,1|(6,0,0)|
