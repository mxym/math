# At most 33 physical 016 lines over any one original projective residue

Zhang, Yongxian

In any putative SRG(99,14,1,2), at any allowed rank and with no marking restriction, fix an **original projective norm-two residue**. At most 33 distinct genuine unoriented 016 fields lie over this single point. This is not a bound on their total over different residues. In particular, with no genuine 026 the sum e of (bucket size minus one) now satisfies 33e≥2z, where z is the total number of unordered pairs within these buckets.

Suppose there are at least 34. Take any 34 and orient them to the same residue representative. Their ordinary products are 2, since only this allowed ordinary product lies in the residue class of 2 (the angular exclusions are [published here](https://github.com/mxym/math/commit/8e5c77ac438d7e63e1415fdaba262452f091ddf0)). Write F for their 99×m column matrix, m=34, s=F1 and M=FFᵀ. Each field has eight +1 and eight −1 sites, A F=−4F, FᵀF=14I+2J. Each nonzero site in a field has exactly four neighbors of the opposite sign and none of the same sign: for a +1 site this follows from Af=−4f and the neighbor matching, or directly from the established 016 support structure (each of its two independent shores has 8 sites, the cross graph is 4-regular). We use the latter structure throughout.

**Two real projectors.** The full negative projector is P=(3I−A+J/9)/7, and the span of the chosen columns has projector Q=(M−ssᵀ/(m+7))/14. Therefore L=126(m+7)(P−Q) is positive semidefinite. If a row has u plus, v minus entries, put d=u+v and s_p=u−v. The diagonal of L at that site is D(p)=56(m+7)−9(m+7)d+9s_p². For distinct p,q with adjacency a and r=M_pq its off-diagonal is C=(2−18a)(m+7)−9(m+7)r+9s_p s_q. Test C²≤D(p)D(q).

The finite diagonal test leaves d≤7 or the all-same-sign d=m. If p has d=m, its neighbors carry 4m signed edge occurrences; since 4m>7×14, there is an adjacent q with d=m as well. Orient all fields positive on p; then all are negative on q. Each chooses three further negative neighbors of p, excluding q and its mate (the latter is joined to q). From the other six matched pairs these triples use three distinct pairs. No two different fields can share any three negative sites: for two oriented fields f,g with common positive independent triple V (negate both if necessary), the integral vector f+g−(3I−A)1_V has sum 33, norm squared 29+2f·g, and value −1 on V. Subtracting its sum from its square is at least six, forcing f·g≥5, impossible here. Thus no two neighbor triples can use the same two sites because they already share q. There are C(6,2)×4=60 admissible unordered pairs of further sites; each triple consumes three. This bounds m by 20, a contradiction. Hence every site has d≤7.

**An integral second moment.** Set K=M+2A−6I. Then K1=22·1 and
K²+14K=8J+2ssᵀ. Indeed M²=14M+2ssᵀ, AM=−4M, A²=12I−A+2J. For any integral vector c the corresponding Kc has sum 22Σcᵢ and square 8(Σcᵢ)²+2(s·c)²−14cᵀKc. On 99 integer sites with sum 99q+b (0≤b<99), its square must be at least 99q²+(2q+1)b by integer convexity. Apply this test for c=e_p and c=αe_p+βe_q, 1≤α≤5, 1≤|β|≤5, gcd(α,β)=1. Here K_pp=d−6 and K_pq=r+2a. No claim is made that these necessary tests characterize the graphs.

The d=7 sites each have sign sum ±7 (diagonal test). Within either sign layer no two are adjacent: their r would be zero if adjacent because a field's same-sign shore is independent, and the two-point PSD inequality fails (at m=34, C=−215 and D=154). Each layer is an independent set, hence has at most 22 sites by the Hoffman bound (14-regular on 99, least eigenvalue −4).

**The count.** Collect site types (u,v) separately. Count all unordered pairs of distinct sites by their endpoint types, adjacency a∈{0,1}, and scalar r; a same-type pair contributes twice as an endpoint. For p of type (u,v) and q of type (x,y), inclusion-exclusion on four sign intersections gives the safe interval
```
−min(u,y)−min(v,x)+max(0,u+x−m)+max(0,v+y−m) ≤ r
r ≤ min(u,x)+min(v,y)−max(0,u+y−m)−max(0,v+x−m).
```
For adjacent pairs r≤0. Apply the two projector and integer tests above, without requiring any coordinate symmetry. Site counts have four exact moments: count 99, total d=16m, total s=0 and total s²=14m+2m². For each rooted site p, sum over q≠p the eight quantities in the left tuple below; the answers are the tuple on the right (subscript p implicit for d,s).
```
(a,1−a,a·s_q,a·r,r,r²,r·s_q,s_q)
  ↦ (14,84,−4s,−4d,−d,14d+2s²−d²,(14+2m)s−ds,−s).
```
These follow from AF=−4F, column sum zero, M²=14M+2ssᵀ and Ms=(14+2m)s. Multiply by each actual site's type count. This supplies 220 exact equations and two upper inequalities on 1852 nonnegative count coordinates. The included 212 nonzero integer multipliers give a coefficient at least 845 on every coordinate, but a right hand side of −1731; both inequality multipliers are nonnegative. This contradicts the original 34-field assumption. Verify from scratch without any optimizer:
```
python3 -IB check.py
```

Independent cold replay PASS: 1852 physical columns, 212 nonzero integer prices, least coefficient 845, RHS −1731. Exit status 0.
