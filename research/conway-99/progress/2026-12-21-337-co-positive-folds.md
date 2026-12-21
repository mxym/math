# Co-positive 337 exchange-sum restrictions under sparse selected support

Zhang, Yongxian

Work in a hypothetical SRG(99,14,1,2) whose graph-wide selected support is contained in {020,024,121,337}, in particular with no unit 016,018,026,226,228,230. All fields in this note are actual graph-coordinate fields; they need not be simultaneously eligible in a common maximal extension. Write D=3I−A and d_x=D e_x. A charge-a field b obeys (A+4I)b=−2a·1 and has sum −11a. Fix a nonadjacent positive pair P={p,q} and any distinct 337s b_i sharing it. With no unit 026 their two common neighbors a,b (here letters for vertices) are negative in each marking. The two exclusive neighborhoods of P each have twelve sites, precisely eight negative in each field. The other 71 sites are far from P and exactly seventeen are negative. Set r_ij=35−|N_i∩N_j|; then 7≤r_ij≤25 and b_i·b_j=37−r_ij. The upper bound follows from the two shared negatives and at least four common negatives in each exclusive 12-site deck. The lower bound follows from the minimum nonzero neutral norm 14, since b_i−b_j is neutral of norm 2r_ij.

## Exact fold formula

Put X=d_p+d_q, Y=d_a+d_b, M=Σ_{i=1}^m b_i, R=Σ_{i<j} r_ij. Both pairs are nonadjacent internally, and all four edges between them exist. The identity D²=7D+2J gives X²=Y²=50, X·Y=−20, b_i·X=26, b_i·Y=−2. Hence for any integers x,y,z the field F=M+xX+yY+z·1 has
```
charge c = 3m+2x+2y−9z,
||F||² = 37m²−2R+50(x²+y²)−40xy+52mx−4my+99z²−22z(3m+2x+2y).
```
This uses M²=37m²−2R and the coordinate sum of M+xX+yY. Nonzero charges rule out the zero field automatically. At charge zero, norms whose exclusion is invoked below are strictly positive.

## Three fields

Take m=3, x=−1,y=0,z=1. Then F has charge −2 and squared norm 172−2R. Norm 24 is universally impossible at this charge, norms 26,28,30 are necessarily units at absolute charge two and absent, and cost below 22 fails the signed sum floor. Therefore **R≤70 or R=75**.

At R75 all exchanges are 25. The three near four-zero sets partition each 12-site deck, because pairs of sets are disjoint at maximal exchange. The three far 17-sets of negatives are pairwise disjoint, again by equality in the elementary overlap bound. The field F is +1 precisely at p,q and the 20 far sites missed by all three negative shores, so these sites form a genuine 22-coclique (change the sign of F). Thus if two exchanges in a triple are 25, the third is at most 20 or is 25. The graph of 25-edges has no K4 because four disjoint four-zero sets cannot fit inside a 12-deck.

For R=70, the same F (norm 32) cannot have a far −2. Adding d_x at such a site would give charge −1 and norm 32+23+2(−14−4)=19, smaller than 21. In coordinate terms no far site is negative in all three inputs at this sum. More generally for R≥68 outside the R75 branch, F cannot have two +2 entries on the near decks. Subtracting their two site vectors gives charge −4; an adjacent pair gives norm at most 32, below the mass floor 44. A nonadjacent pair gives norm at most 46, and both distinguished sites would then be −1, requiring cost at least 48 for coordinate sum +44. Thus at most one near site is missed by all three fields if R∈{68,69,70}.

## Four and five fields

For m=4, x=−2,y=0,z=1, F has charge −1 and squared norm 299−2R, hence **R≤139**. At equality −F is a 121, positive on p,q and negative on a,b. For any near-exclusive site with n negative selections among the four fields, F=3−n; at a far site F=1−n. Unitarity forces every near site into at least two selections and every far site into at most two. A near site selected four times is a positive neighbor of its deck's root in −F. At least one of the two decks has no such site because the 121 has only one positive edge and p,q are nonadjacent.

For m=5, with the same x,y,z, F has charge two and squared norm 462−2R. As above **R≤215 or R=220**. At R220, the genuine 222 contains exactly the four near-exclusive sites selected negatively in four of the five inputs from each deck, together with the fourteen far sites selected negatively in two of the five. This follows since F is all nonpositive and unit, with values 3−n on the near decks, 1−n far, and zero at p,q,a,b. The near frequencies must therefore be 3 or 4, the far frequencies 1 or 2, with the stated counts by the fixed marginal sums.

## Eighteen fields

Write n_w for the number of negative selections of each vertex w. Then 2R=Σ_w n_w(18−n_w), directly counting the support differences. The two fixed common negatives contribute nothing. A near deck has 12 sites with total multiplicity 144; by minimizing the sum of squares its contribution is at most 12·12·6=864. The far deck has 71 sites and total multiplicity 306, so their optimal frequencies are forty-nine 4s and twenty-two 5s. Its contribution is at most 49·4·14+22·5·13=4174. Thus 2R≤5902 and R≤2951.

Now use x=−8,y=−1,z=4 at m=18: the fold is neutral, of squared norm 5918−2R. The two largest conceivable integer R, 2951 and 2950, give the absent neutral norms 16 and 18. Thus **R≤2949** for any specific family of eighteen under the selected support, not merely on average over extensions. No use of a nonzero-neutral minimum is made at norm zero. At equality the folded norm-20 field has independent shores: if it had a positive edge e, D1_e−F would have charge two and squared norm 28 and would be a forbidden true unit 228. The same conclusion holds for each sign by negation.

These constraints restrict real co-positive families, but do not yet exclude a family of eighteen, prove that a maximal triple occurs, or exclude the support {020,024,121,337}.
