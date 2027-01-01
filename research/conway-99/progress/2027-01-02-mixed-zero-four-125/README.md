# Four exclusive 125 receipts per four-site perpendicular Fano/ordinary pair

Zhang, Yongxian

Let B₀,₂ count genuine unoriented Fano/ordinary-016 pairs of product zero meeting on four sites. In a putative SRG(99,14,1,2), the four sites of each such pair induce **exactly two disjoint edges**, one with relative signs agreeing and one disagreeing. At every station rank each pair gives **four distinct genuine 125 fields**, and no two pairs share a field. In particular 4B₀,₂≤G125, where G125 counts actual signed-unit fields of norm 25 and sum −11, not marked sites or both charge signs. At station rank 38, with no palette assumption, the simultaneous bound is
~~~
m₁ + O + 2B₀,₁ + 4B₀,₂ ≤ G125 .
~~~
Here B₀,₁ counts perpendicular mixed pairs meeting on two sites, m₁ counts unoriented Fano pairs of absolute product one, and O counts unoriented ordinary pairs of absolute product one with an opposition in their acute orientation. No term should be charged a second time after using this sum. This does not exclude every B₀,₂ pair or all perpendicular mixed contacts.

## Two actual edges

Write c_p=(3I−A)e_p. Its inner product with a neutral −4 field v is 7v(p). Its own norm squared is 23; the squared norm of c_p−c_q is 42 or 56 according as p,q are nonadjacent or adjacent. The [mixed overlap table](../2026-12-24-all-fano-016-mixed-sidon-and-wedge-inventory.md) puts one common site in each of the four sign cells in this perpendicular case. For an arbitrary marked common site u orient the Fano f and ordinary d uniquely with f(u)=+1, d(u)=−1. Let v be the other opposition. Cross edges from u,v to either agreement are forbidden by the independence of each shore.

If u and v were not adjacent, H=f−d−c_u+c_v would have norm 30+42−56=16 and be an ordinary 016 (the neutral small-norm classification). It has H(u)=−1,H(v)=+1 and H·d=−2. Thus H and −d, at product +2, have at least two oppositions and hence at least four agreements. At least two agreements lie in one shore. The [all-rank ordinary same-shore classification after exclusion of light pairs](../2027-01-02-all-rank-ordinary-no-light-pair/) allows only a heavy square of product four, or a pure intersection of two same-shore points with no other common site. Neither is possible. Reorient to reach the same conclusion on the agreeing pair. This step is where the all-rank no-light theorem is used.

## Construction and unmarked uniqueness

Put Y=c_u+d−f; it has norm 23+30−28=25, sum −11, and Y·f=−7, Y·d=9. It takes +1 at u,v. At all neighbours of u other than v there is no f-positive or d-negative, so Y is 0 or −1 there. Away from u and its neighbours only the difference of ordinary and Fano remains, already unit-valued there. Thus Y is genuine. Its positive shore consists of the isolated edge uv and five other points. Of the five, three lie exclusively in d-positive, two exclusively in f-negative. Indeed u sees four points in each of those two shores, one shared (v); one further site of each shore is an agreeing site, not a positive of Y; this leaves 8−4−1=3 and 7−4−1=2. No one of these five sees v, by shore independence. Edges among the five run only between the two groups.

For any second source at a positive u′ of this same Y write Z′=c_{u′}−Y=f′−d′, using the same orientation convention. If d(u′)=0 then d·Z′=−9. For a different d′ the sum of the two cross-product caps is 4+4; for the same unoriented d′ its product against Z′ has magnitude 16 since f′ is perpendicular. Hence d(u′)≠0, and the analogous conclusion holds with the sources interchanged. At u′=u, Z′=f−d recovers f and its sign: the intended f has product 14 whereas any other Fano has absolute product at most eight. Then d too is recovered.

If u′ is outside uv then it is one of the three d-positive exclusive sites, and f(u′)=0. The two marked edges are distinct components of the positive shore, so by exchanging sources one has d′(u)=+1 too. The two Fanos are distinct even up to sign, since f′ is nonzero at u′. Now f·Z′=7, forcing f·f′≥3. The only possible signed Fano product in [3,4] is +4, so f·d′=−3. But f(u)=d′(u)=+1; this would be an opposition in the acute mixed orientation. At absolute product three the short difference is unit, so this cannot happen.

Finally if u′=v, the other endpoint of its isolated positive edge must be u. Therefore f·Z′=0, or f·f′=f·d′. The two Fanos are oppositely aligned on both ends of uv. They cannot be the same unoriented axis by the mixed cap. By the [ordinary real Fano contact geometry](../2026-12-31-fano-125-127-inverse/README.md), distinct Fanos oppositely aligned on an edge have product −2 or −4. Yet f and d′ *agree* at u and v. Either proposed negative product would have an opposition after reversing orientation, forbidden at [mixed absolute product two](../2026-12-28-genuine-fano016-angle-two/) and at four by the unit short difference. This exhausts all possibilities. Each of the four marked sites of every perpendicular four-contact pair therefore purchases a different unmarked 125.

## Simultaneous disjointness

Use the existing [red-Fano 125 injection](../2026-12-31-fano-125-127-inverse/) and [opposed ordinary 125 injection](../2027-01-02-125-acute-fan-cost/) in their common rank-38 scope. Their targets are already mutually disjoint. In either case Y=c_r−a−b for an isolated positive r where both parents equal +1; the parents are both Fano in the first case and both ordinary, with a·b=−1, in the second.

In a putative collision r is not u,v. If r lies in the five-point part's f-negative group then d(r)=0, so d·(a+b)=−9. With different ordinary parents or two Fanos the cap is eight. If d is an ordinary parent up to sign then the magnitude would be 15, not nine. Otherwise r is d-positive exclusive, hence f(r)=0. Thus f·(a+b)=7. Both parents are different from f (they contain r), so each product is positive and they must be 3 and 4 in some order. Two Fanos have no product three with f. Two ordinary parents at these products have no oppositions with f. However (a+b)(u)=−1 because r is isolated and Y(u)=+1. This contradicts f(u)=+1. The four new receipts per pair can all be added to the two older populations.

## Also include perpendicular pairs meeting in two sites

In fact, writing B₀,₁ for the number of perpendicular mixed pairs meeting in two sites, one has

    m₁ + 2B₀,₁ + 4B₀,₂ ≤ G125                        (any station rank),
    m₁ + O + 2B₀,₁ + 4B₀,₂ ≤ G125                    (rank 38).

The [whole-field mixed inverse](../2026-12-24-mixed-fano-016-and-ff-125-whole-inventory.md) already gives two distinct receipts per two-site pair. Each has an isolated positive anchor r and form Y=c_r−f−d, with f(r)=d(r)=+1 and f·d=0. Those receipts are disjoint from the Fano-pair ones and from every four-site receipt: two different mixed origins cannot be at nonadjacent positive anchors of the same field, and an anchor on an isolated edge cannot coincide with an isolated vertex. Here the signed mixed convention agrees with the cited inverse by reversing d in the four-site construction.

Only disjointness from the O receipts is new in this extension. Suppose Y=c_s−a−b is also such a receipt. The case s=r gives f·(a+b)=14, impossible since each mixed product has magnitude at most four. Otherwise the isolated positives r and s are nonadjacent, so f(s)+d(s)=−1. If d(s)=0 then d·(a+b)=9 since d·Y=−9. This is impossible: the magnitude is at most eight for unrelated ordinary axes, and fifteen if a or b is d up to sign, since a·b=−1. Thus f(s)=0, and f·(a+b)=7 since f·Y=−7. The two products must be +3 and +4 in some order. Neither ordinary axis can then oppose f anywhere. But (a+b)(r)=−1 and f(r)=+1. This completes the simultaneous bound without adding separately maximized stocks.

Run `python3 -IB verify.py` for the exact two-mark arithmetic and finite sign checks; the cited geometric inputs are not assumed established by that short calculation alone.
