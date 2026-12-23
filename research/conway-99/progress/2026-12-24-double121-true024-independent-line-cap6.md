# A true 024 axis can pay at most six principal edges with two 121 directions

Zhang, Yongxian

Consider any hypothetical SRG(99,14,1,2), with no rank or missing-family assumption. Write V=G121 for the graph-wide unit charge-one norm-21 population and N024 for the directed true neutral norm-24 population. Let I024 count the *unoriented* true 024 lines with independent shores. The physical root-edge bound gives m(e)≤2 unoriented centered reflection lines per physical edge e and V=2Σ_e m(e). Write E₂ for the number of edges with m(e)=2. Then
```
2E₂ ≤ 6 I024,       V ≤ 1386 + 6 I024 ≤ 1386 + 3 N024.
```
Indeed E₂≥V/2−693. This supplies a lower bound of (V−1386)/3 on oriented N024 without presuming that every 024 can pay.

For a doubly occupied edge pq with triangle cap r, write z,z′ for signed centered fields f−(d_p+d_q)/2. They have squared norm 12. The published all-rank two-direction cap gives z⊥z′ with their two dark six-cycles disjoint and anticomplete. The active exclusive wings X=N(p) minus {q,r}, Y=N(q) minus {p,r} consist of 12 half-sign sites each in both directions. Each dark cycle has entries ±1 alternating, everything outside the two wings and its dark cycle being zero. Each active wing site sees exactly one dark of the given direction, of opposite sign; in the wing mate pairs the signs are reversed. See `2026-12-21-all-rank-two-direction-cap/README.md` and the opening and “Where these points can lie” of `2026-12-20-cost21-six-exceptional-dark-witnesses.md`.

Each x∈X has exactly one neighbor in Y: its second common neighbor with q, besides p, cannot be r by the edge matching in N(p). They form a perfect cross-matching. For either z, its −4 eigenrow at x, after the mate contribution −z(x) and unique dark contribution −2z(x), forces the cross-mate to contribute −z(x). In particular the cross-products z(x)z′(x) are preserved, both by wing mates and by cross-mates. The aggregate on each dark cycle has no contribution from the other centered field, and the root triangle has none. Orthogonality z⊥z′ therefore makes exactly six agreements and six disagreements in each of X,Y. Both w=z+z′=f+f′−d_p−d_q and w'=z−z′ are integral true neutral unit 024s; their lines are distinct (z,z′ independent). Either sign choice for w is covered. For a fixed orientation w the six nonzero sites on each wing are three opposite mate pairs. Every nonzero wing entry has opposite-signed neighbors on its two darks and under both the wing and cross-mates. The two dark cycles have no same-sign internal edges and no mutual edges. These account for all possible edges in the support, so each shore of w is independent. The root sites p,q have height three and r is blind. Here h is the number of neighbors in one shore of w for any zero of w.

**The marked edges form a matching.** For one participating edge pq, each of the six zero sites in X sees a site of each dark cycle, both genuine nonzero w-sites, so its height is at least one. The calculation at p gives Σ_{x∈N(p)} d_P(x)=(A²1_P)(p)=24−3=21, with P the 12 positive entries. The three negative sites among the six nonzero neighbors of p have four positive neighbors each; the positive ones have none. Among the 8 zero neighbors, q costs three and r costs zero. The six remaining must have height exactly one. Thus q is the only height-three zero neighbor of p and r its only blind neighbor. The argument is symmetric at q and for either orientation of w. Consequently if k marked edges use this same w-line they have 2k distinct height-three endpoints. At each blind cap s, Σ_{N(s)}h=24 counts the two parents of each positive support site. Every marked edge with that cap uses 6 units, hence at least ceil(k/4) distinct blind caps are needed. For m=12 independent shores the zero-height moment is n0=15−Σ_{h≥3} C(h−1,2)n_h; in particular n0+n3≤15. Hence 2k+ceil(k/4)≤15, giving k≤6.

**There is no invisible multiplicity in (w,pq).** Given the physical line and edge, fix one sign for w. The twelve nonzero support sites outside X,Y are precisely the two induced mutually anticomplete cycles, identifiable as the connected components. Assign each cycle to one centered field (interchange does not change the unordered directions). On the assigned cycle that field equals w. For each active wing site x the field's value on x is minus one half the value of its unique dark neighbor. The remaining coordinates of the centered field are zero. This recovers both directions uniquely for w=z+z′; the w=z−z′ convention merely reverses one chosen orientation. Distinct physical edges may give the same line, but at most six of them can do so as shown. Summing the two lines arising from each edge proves the claim.

## Joint supply with unit r=26 long 337 tickets

Here N024[e] is the **oriented** number of true 024 fields with e edges in each shore, and L26 counts only the selected unit-X cross-short-component 337 tickets with radius 26. Put K=max(0,G121−1386). Every statement holds in any candidate graph, without a missing type or rank restriction. The simultaneous prices are
```
2K+L26   ≤  6N024[0]+2N024[1]+  N024[2],
4K+3L26  ≤ 13N024[0]+6N024[1]+3N024[2],
 K+L26   ≤  4N024[0]+2N024[1]+  N024[2].
```
In particular the former standalone supply bound for L26 can pay the forced double-121 marks **without separate budgets**.

For each physical unoriented line count k actual double-direction principal edges paying that line, and l eligible height-four zero roots with four opposite-signed mate pairs (the other six neighbors zero). The 881c6f47 inverse gives Σk=2E₂≥K, k=0 unless e=0, n3≥2k, and n0≥ceil(k/4). [The four-opposite-pair supply theorem](2026-12-24-unit-long-slot-020-022-024-actual-supply.md) gives Σ2l≥L26, and when l>0 it gives at least two blind neighbors at each such root and e≤2. The norm24 height-zero identity gives n0+n3+3l≤15−5e; higher heights and the shore-degree collision term would only reduce the right side. Thus e≤3 always. At e=0, l=0,1,2,3,4 force respectively k≤6,5,3,2,0 (if l>0 use n0≥2), so simultaneously k+l≤6, 2k+3l≤13, k+2l≤8. At e=1,2,3, k=0 and l≤2,1,0 by the four-opposite-pair theorem. Now sum over physical lines, observing N024[e] is twice their count.

In the original rank38 coordinate chart let N024=ΣN024[e] and E24=Σe N024[e]. All neutral norm24 fields are unit: a ±2 station shift of suitable sign would give charge one cost ≤19, below 21. The one-shore edge total E24=693·344·atom474, canonical label [1,"W",[-7,87,2,2]] (charge0 cost24, adjacent values +1,+1). Thus the following weaker directly linear bounds also hold:
```
K ≤ 3N024−E24,        K+L26 ≤ 4N024−(4/3)E24,
2K+L26 ≤ 6N024−2E24,  4K+3L26 ≤ 13N024−(13/3)E24.
```
The first follows independently since K≤3N024[0] and the oriented e≤3. For each other row the linear coefficient for each e majorizes the listed physical-bin price and agrees at e=0 and e=3. They are distinct upper bounds on one supply and must not be added as though the K or L26 objects were disjoint between them.