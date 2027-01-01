# At most one effective ordinary exception per paid nonedge

Zhang, Yongxian

In the rank-38 Conway graph problem, on every palette the total exceptional allowance required in the ordinary unused-edge transfer satisfies

    Σ δ′ ≤ P* ≤ P₃,

where P₃ counts nonedges bearing three opposite ordinary 016 fields, and P* counts just those nonedges for which a common neighbor has height two on the paying genuine 018 field. This halves the coefficient 2 in the [previous global payment](../2027-01-01-ordinary-pencil-matching-price-573/README.md). The local δ′ is the sharpened quantity below, not the old allowance counting every possible marked pair.

**At a particular common neighbor.** Fix the two paid endpoints x,y. Write B for the oriented genuine 018, and f₁,f₂,f₃ for the ordinary fields positive at x and negative at y as in the [source inverse](../2027-01-01-ordinary-opposite-triple-blind-matching/README.md). Besides three copies of x, the positive sites of these sources, counted with multiplicity, consist of the nine positive B-privates once each and all twelve y-exclusive tips once each. None of the two common neighbors c,d of x,y belongs to any source. The vertices c,d are nonadjacent: otherwise they have the two common neighbors x,y on an edge. For t=c or d, the unique common neighbor of t and y is therefore y-exclusive. Write h_B(t) for the number of t's neighbors in one B-shore. It follows that

    Σᵢ h_{fᵢ}(t) = 3 + h_B(t) + 1.

The individual terms are 1 or 2: each includes the positive root x, and an exterior ordinary height is at most two. This last bound also follows from the ordinary C8 atlas: an external vertex meeting three positive sites would need three positive pairs all having residual codegree; these eligible pairs form a triangle-free graph. Thus *exactly* 1+h_B(t) of the three sources have ordinary height two at t. In particular h_B(t)≤2, and all three have height two exactly when h_B(t)=2.

The independent-shore [022 receipt identity](../2027-01-01-ordinary-opposite-022-shore-cost/README.md) gives, with r the number of six-edge private blocks and eᵢ the internal edge count on either shore of fᵢ−B,

    e₁+e₂+e₃ = 3 − r − h_B(c) − h_B(d).

Consequently at most one of c,d has B-height two. This is a single-pencil argument; B itself may pay other pencils. No absence of 018, 026 or any other additional marker is assumed.

**Why the smaller allowance suffices.** At a nonempty center t in [the local exceptional-pair rule](../2027-01-01-ordinary-exceptional-pair-bill-561/README.md), count D′_t among its eligible unordered nonmate pairs on unused tips: count a pair only when three distinct opposite ordinary sources containing its tips have exterior height two at t. In counting incoming incidences, only exterior height-two ordinary fields occur. Every other pair contributes at most two opposite-source occurrences at t, even when some further opposite source of height one exists there. The same-shore and mate contributions are unchanged. Thus I≤z+2v′+D′_t+12w′+R*, with the original notation. The unchanged cancellation bound gives the second outgoing inequality. Replace w′ by w and put δ′_t=min(v,D′_t), just as in the local rule: D′_t≤v′, and an increase of one in the mate upper bound loses at most one unit of exceptional allowance per step of the nonmate truncation. A physical pair has only the two candidate centers c,d, of which at most one qualifies, proving the displayed global bound. It is not necessary that the qualifying center be nonempty or use both tips; this only makes P* an upper bound.

**Which 022 lines can pay.** Each pencil counted by P* has Σ eᵢ≤1. Its three distinct actual 022 source marks therefore consist of at least two zero-edge owners and no two-edge owner. The [three marks per 022](../2027-01-01-ordinary-opposite-022-three-marks/README.md) bound gives simultaneously

    2P* ≤ 3L₀,      5P* ≤ 6L₀+3L₁.

The second inequality assigns weights 2,1,0 to a mark on an owner of types 0,1,2. These are alternate budgets for the *same* marks and may not be added as disjoint payments.

For the published transfer rate 4,820,000 and divisor 40,000, the toll in inventory units is at most (241/2)P*. With a nonintegral upper bound retain the rational value, or double the exterior inequality before taking an integer ceiling. This proof does not itself rule out three sources at a pair, establish the graph's nonexistence or assume the four-pencil computational theorem.

Run `python3 -IB verify.py` for the ordinary C8 exterior-height check, both endpoint alternatives and the two owner weights.
