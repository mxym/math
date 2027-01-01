# The real residual at a common blind point of Fano axes

Zhang, Yongxian

Let distinct genuine Fano axes have a common blind vertex x in the
putative SRG(99,14,1,2). Write S_i for a fourteen-site support and W_i for
its fifteen-site blind set, with indicators understood. Let B,H be the
simple adjacency matrices of absolute-two and absolute-four contacts in
the selected family. Then **7I−B+H is positive semidefinite**. In
particular, if seven members have all absolute products two, at most one
of the 84 points outside the closed neighbourhood of x is bright to all
seven. Bright means outside both support and blind set. If this exceptional
point exists, its twelve remote neighbours have a forced profile below.
Eight pairwise blue Fanos cannot share a blind point at station rank 38.

For clarity the real calculation uses the physical intersection
[table](../2026-12-31-fano-venn-cubic-native/) and the usual genuine Fano
contacts of absolute products 1,2,4. For the four-contact product use
the [absence of the cheap type](../2026-12-31-fano-four-no-cheap-edge/)
together with the all-palette heavy four-contact classification (the
calculation for seven or eight blue members uses no four-contact data).
The four-contact entry below is for a heavy pair, not the obsolete cheap
intersection table.

Set T_i=S_i+2W_i−4/9. This is a real −4 eigenvector, being the sum of
the two physical Hoffman endpoint indicators centered by 4/9. Its
squared norm is 490/9. For distinct axes, in increasing order of absolute
product, the triples
(|S_i∩S_j|, |S_i∩W_j|=|S_j∩W_i|, |W_i∩W_j|) are (1,3,3), (2,2,2),
(4,2,5); hence their T-products are 49/9, −14/9, 112/9.

The −4 projector is P=(27I−9A+J)/63. At x each T_i has value 14/9;
at each neighbour it is −4/9 since every neighbour of a blind point
is bright. Subtract the common projection (7/2)P e_x. Every residual
vanishes on x and all its neighbours; at a remote y its value is
S_i(y)+2W_i(y)−1/2. Subtracting 49/9 from every Gram entry gives precisely
7(7I−B+H). In particular the sum R of any m selected residuals has
squared norm 7m(8−m)+14(r+2h), where r,h count their unordered red and
strong pairs.

For seven blue members this norm is 49. The 84 half-integer remote
entries already cost 21. At a common bright remote y the value is −7/2,
costing another 12. The eigen-equation requires its twelve remote
neighbours to sum to 14 (the other two neighbours are tips at x).
The least squared norm of twelve half-integers summing to 14 is 19,
attained only by eight +3/2 and four +1/2. This costs 16 more than their
baseline, exhausting 49. All other remote coordinates therefore have
absolute value 1/2, proving uniqueness. The sum is zero. In the exceptional case, among all 84 remote points the total multiplicities
of −7/2, −1/2, +1/2, +3/2 are 1,46,29,8, respectively (the +1/2
neighbours are included in the latter +1/2 total).

For eight blue members the norm is zero. The identity on all 84 remote
points gives Σ S_i+2ΣW_i=4. The supports avoid x and its neighbourhood,
so their eight binary indicators sum to zero on the whole graph. At
rank 38 this contradicts the established [pure-blue support independence](../2027-01-01-fano-eight-odd-support-twelve/).

**The perfect 26-axis matching.** At rank 38, assume F=26,h=13. The
eight unoccupied points Z induce four independent edges. Every other
point has four supports, and every point of Z is bright to every axis;
these assertions do not require the equitable partition. At such a
covered point x the four axes spend 16 support-tip occurrences. By
[coedge at most two](../2027-01-01-fano-coedge-at-most-two/) and
[the four-site single-tip theorem](../2027-01-01-fano-four-single-edge-34/)
at least two occurrences are single. Consequently at least nine distinct
neighbours are covered, so t=|N(x)∩Z|≤5. A common blind point of seven
pure-blue members would be outside Z and have at least three remote
points of Z all bright to those members, contrary to uniqueness.
Thus **no seven pure-blue axes share a blind point in this layer**.
This does not bound the number of arbitrarily coloured axes blind at x,
nor rule out the perfect matching.

**Quantitative puncture test.** More generally, let p of the co-blind
axes be selected and let C consist of l remote points bright to all of
them, spanning j physical edges. At every such point every residual is
−1/2. Project the point vectors onto the subspace of real −4 fields
vanishing on the closed star. For remote points y,v the new projector is

    P′(y,v)=(24[y=v]−8A(y,v)+2−3|L_y∩L_v|−|L_y∩M L_v|)/56,

where L_y is the two-tip label and M the mate permutation. Indeed the
fourteen-tip block of 63P is 27I−9M+J with inverse I/24+M/72−J/576.
It spans the centre's projection by the eigen-equation. Taking its Schur
complement proves the formula. Thus 56||P′1_C||²≤18l+2l²−16j=:D.
For any real coefficients c the residual combination evaluated against
1_C is −(l/2)Σc. By Cauchy this gives the PSD inequality

    D · 7(7I−B+H) − 14l² J  ⪰ 0.

In the perfect-matching layer choose all p=2+2t axes blind at x and let
C be the 8−t remote points of Z. Then j≥max(0,4−t). Evaluation at the
constant vector gives r+2h≥3,13,26,42 for t=2,3,4,5 respectively,
where r,h count pairs in this particular co-blind family, not global
contacts. These are necessary bounds only.

    python3 -IB verify.py
