# Four one-cap directions on an actual square: an even sum forces four genuine 230s

Zhang, Yongxian

Work in a hypothetical strongly regular graph with parameters (99,14,1,2), at **any rank and on any palette**. For the station columns write d_x=(3I−A)e_x and D_X=sum_{x∈X}d_x. A charge-q integral field b has sum −11q and (A+4I)b=−2q·1. A genuine 226, for example, is signed-unit of charge two and squared norm 26; it has two positives and twenty-four negatives. All inner products below are ordinary integer coordinate products.

## The full square and its parity

Let C be an actual four-cycle on p,q,h,k, with diagonals pq and hk. Choose four distinct genuine one-negative-cap 226s, one for each choice of a positive diagonal and one of its two corners on the other diagonal as its negative cap. The other cap is zero. No repeat within a direction is needed. Let S be their sum and W=S−D_C (charge four). A square supporting all four directions will be called full; the theorem concerns these four chosen fields, not all 226s.

We recall the [actual one-cap square decomposition](https://github.com/mxym/math/commit/7a687e8813d37577b731962ff9b91b38bfedbfb7). The four triangle leaves, one for each edge of C, are all negative in each mother. The other near sites are four disjoint ten-site wings V_c, each seeing just its corner c. For an individual mother, there are five ordinary negatives in each wing of a positive corner, four ordinary isolated negatives X in the wing of its zero cap, none in the wing of its negative cap, and five further isolated negatives outside the corner neighborhoods. This accounts for 1+4+10+4+5=24 negative sites. A leaf sees its two incident corners and no third corner (the opposite corners already have both common neighbors in C). The leaves are distinct by the same common-neighbor restriction.

On the four corners S=D_C=1. At each leaf W=−4−(−2)=−2. On wing V_c put j equal to the number (0,1,2) of negative signs in the two mothers with c positive; put x=1 or 0 according as the site belongs to the four-set X of the only mother with c as zero cap. Then W=1−j−x. At a remaining exterior site W is the negative of its occupancy in the four far five-sets. In particular W≤1 everywhere.

Suppose W is even. J=W/2 is an integral charge-two field with no positive coordinate. At a site of value ≤−2 its neighbor sum would be −4−4J(x)≥4, impossible. Thus J is the negative indicator of a 22-coclique I: its coordinate sum determines the size, and its field equation gives independence and four I-neighbors per exterior site. No bound on how many far sites four different mothers could share is needed for this step.

On each wing W is even precisely when x is the indicator that the two same-diagonal signs agree (j=0 or 2). Their two negative five-subsets of a ten-set have equally many common negatives and common zeros. Since X has size four, there are two of each and six disagreements. Only the two common negatives belong to I. Each occupied far site belongs to exactly two of the four five-sets, since W=2J. Consequently I has four leaves, two ordinary tips in each of four wings, and ten occupied far sites. Every mother b has **none of its positives** in I and has **exactly fifteen of its negatives** there: four leaves, two common tips in each positive wing, two of its four zero-cap-wing isolates, and its five far isolates. There is no corner in I. Thus U=J−b is a genuine oriented 018 (norm 22+26−2·15=18). It has seven negative sites and no positive site in I, J·U=7, and different mothers give different U.

## The actual height payments

For an oriented genuine 018 U put A_+ and B_- for its two independent nine-site shores and k_U=(D_supp(U)+2·1−U)/2. The [all-rank height theorem](https://github.com/mxym/math/commit/6c86bba68b6743e59d319ca933a56cdb36c8dc16) gives an integral neutral field of norm 36; k_U=0 on A_+, k_U=1 on B_-, and k_U uniquely determines oriented U. The [previous common lift](../2026-12-24-four-color-222-226-short-complement-price.md) already proves the 230 consequence for a seven-contact pair and gives the oriented-018 multiplicity at most five; we include the direct norm computation and apply it to all four distinct mothers of the same square.

More generally, for an arbitrary physical Hoffman coclique I put a=|I∩A_+|, b'=|I∩B_-| and J=−1_I. Since J·d_v=7J(v)+4, direct expansion gives
~~~
J·k_U = [−7(a+b')+72−44−(b'−a)]/2 = 14−3a−4b';
Z=J+k_U,        Z²=86−6a−8b'.
~~~
At each of the 9−b' sites in B_- outside I, Z is +1. An integer charge-two field with u such positives has squared norm at least 22+2u (use the absolute mass). Thus a+b'≤7. Equality requires one empty shore: if both are nonempty, a single marked positive needs four negative neighbors outside I, so b'≤5 (and vice versa); if both are at least two, a pair of marked positives needs two four-subsets among 9−b' sites overlapping in at most two, forcing b'≤3 (and vice versa).

In particular at (a,b')=(0,7), Z is an actual charge-two norm-30 field and necessarily signed-unit. For a positive value ≥2 subtract its station: the result has charge one and norm at most 17, below its floor 21. For a negative value ≤−2 add its station: charge three and norm at most 33, below 33 for values ≤−3, and at a double there is now a positive entry at the pivot, impossible at norm 33 and sum −33. Thus Z is a genuine 230 and J·Z=8. With opposite angular sign reverse U. In the four-mother application these are **four distinct 230s for the same I**, by injectivity of the height construction.

Pick at most one even quartet per distinct physical square to form a census E. A fixed pair (J,Z) determines k_U, then U, then b=J−U. The two positives of b and their two common neighbors determine its unique square. Therefore
~~~
4 E ≤ #{(physical Hoffman J, genuine 230 Z) : J·Z=8}.
~~~
One cannot count different retained choices on the same square separately by this argument. Since each oriented 018 has at most five such Hoffman incidences by the cited common-lift paper, one also has 4E≤10N with N the number of unoriented true 018s. In any **no-genuine-230** palette, W modulo two is nonzero for every full square and every quartet of the indicated kind. It lies in the binary kernel of A by the field equation. In particular in the dense L+226 retained regime g≥7944, at most 8316−g≤372 of the 2079 physical squares can lack a direction, so at least 1707 distinct squares must realize the odd case. This is not an exclusion of those squares and does not assert that their binary words are different.

Independently of the square: in the absence of actual 230, every physical Hoffman meets a genuine 018 support in at most six. In particular a native Hoffman, whose integral neutral pairings are divisible by seven, is perpendicular to every genuine 018, without assuming no 226. If in addition genuine 228 is absent, every physical Hoffman has absolute 018 product ≤4. Indeed a mixed intersection already has imbalance ≤4; for pure sizes six and five, J−U with the negative shore marked is signed-unit of norm 28 and 30, respectively. The larger pure case seven is the height payment above. No native assumption enters the last absolute bound.

Run `python3 -IB verify.py` for the integer shell, sign and wing enumeration. No graph construction and no assumed graph automorphism enters the proof.
