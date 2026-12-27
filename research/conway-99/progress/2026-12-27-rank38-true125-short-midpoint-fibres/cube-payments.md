# Short midpoint cubes: a common-positive budget and uniquely reconstructible 121–016 invoices

Zhang, Yongxian

**Scope.** Use the rank-38, no genuine 018/no genuine 026 hypotheses of the [midpoint theorem](README.md). The spending rule for an individual norm-16 translation below needs only absence of genuine 026, not rank 38. This is a restriction and a global injection for three-pair midpoint fibres, not a bound on all short contacts or an exclusion of a whole support.

First, the earlier upper bound two at s=28 improves to **one**: two distinct inverse pairs there would yield two perpendicular genuine Fanos as the two halves of their differences, impossible by the [unconditional no-orthogonal-Fano theorem](../2026-12-24-no-orthogonal-fano/). At s=30 the halves are a perpendicular Fano and 016; do not assume that mere perpendicularity forces common support.

## Paying for a whole six-edge cycle

In a three-pair fibre, write S for the fixed sum, c for the number of coordinates at which S=+2 (common positives of every input), f_1,f_2,f_3 for the consistently oriented smaller halves, and θ∈{2,4} for their common actual pairwise product. The six actual sources are
```
Y_ε=(S+ε_1 f_1+ε_2 f_2+ε_3 f_3)/2,   ε∈{−1,+1}³ minus its two constant triples.
```
They form a six-cycle with a genuine Fano or 016 translation on each edge (two opposite edges per axis). Let t_e be the number of positives removed, equal to the number added, on traversing edge e. Let τ_− be the number of points on all three short supports with S=-1. Then
```
Σ_edges t_e = 14−2c+2θ−2τ_−.
```
For a direct pointwise proof, each vertex contributes one half the count of cycle edges on which membership in the positive shore changes. This equals one third of the number of positive sources at the vertex, minus twice the indicator of S=2, plus two thirds of the sum of the three products f_i(v)f_j(v), minus twice the indicator of the triple-overlap negative-S event. To verify, the agreeing-axis theorem lets all the nonzero f entries at a point be one common sign. Test these patterns and S∈{−2,−1,0,1,2}, discarding those where any of the six actual fields is nonintegral or not 0,±1. This is 25 patterns; the independent verifier checks each. Globally each of the six sources has seven positives.

Every real edge needs t_e≥2. For Fano translations the charge −1 midpoint transfer has norm 14t_e−3, at least 21; for 016 translations the neutral transfer has norm 14t_e−2, which cannot be negative or 12. See the [integral transfer identity](../2026-12-27-true125-all-pairs-clean-transfer/), whose q formula holds without any clean endpoints. Therefore c≤1+θ. In particular the s=38 three-Fano/angle-two alternative cannot have four common positives at all (and at c=3 all six edges must use t_e=2).

For θ=4 every two axes share two positive and two negative sites. Indeed they have exactly four agreeing sites with no opposite sites. If three shared one sign, reverse both axes if necessary, marking three common positives a,b,c. These roots are nonadjacent because physical 014 and 016 shores are independent. The charge-three field d_a+d_b+d_c−f_i−f_j has squared norm 81+||f_i||²+||f_j||²+8−84≤37, while its three positive entries at a,b,c require at least 39. Contradiction.

Thus the two parallel t_e's on each axis agree. On the support of f_i their pair-sums are S+u,S−u with u=f_j−f_k. Each takes only ±1 there and the two numbers of +1 entries differ by Σ_supp(f_i) u=0, since both overlaps have two sites of each sign. Each count is twice the t_e of that edge. If c=4 there are only the axis multiplicities (2,2,2) and (2,2,3), up to permutation. Thus for s=38 only the one-Fano/two-016 triple remains, and **at least one of its 016 directions has both parallel edges at t_e=2**.

## No multiplicity factor for the (121, unoriented 016) invoice

Let {Y,Y'} be a genuine 125 pair with Y−Y'=±D for some genuine unoriented 016 and t_e=2. Set K=3I−A and
```
q=(Y+Y'+K|D|)/2+1.
```
The genuine 016 board has 8+8 independent-shore sites and 11/64/8 exterior sites seeing 0/1/2 vertices of each shore. On its 16 sites q equals 1 on the four selected positives (two from each shore, counting either endpoint), zero elsewhere. On an exterior site v of height h, q(v)=Y(v)+1−h. This is neutral of norm 26 and cannot be signed-unit. A positive double z has height 0, and gives T=d_z−q; a negative double z has height 2 and gives T=d_z+q. In either case T is an actual signed-unit 121, T(z)=1 (the charge and norm are one and 21), and T·D=0 because q·D=0 and D(z)=0. Existence of the double, not a floating enumeration, is the no-026 input.

Each actual (T,D) determines **at most one** such source pair, across the entire graph. In the positive-pivot case the ordinary coordinate sum of T over the support of D is −4 (the four selected sites are its only nonzero entries there, all negative). In the negative-pivot case that sum is 0: the four selected positive contributions cancel the four neighbors of z on D. Hence the sign is uniquely known from (T,D). For the same sign two proposed pivots z≠w give q−q'=±(d_z−d_w), whose value at z has magnitude at least three. But orient both pairs with the same D: corresponding 125 endpoints then have difference exactly q−q', and two signed-unit fields differ by at most two at each point. Thus z, hence q and the pair, are determined. If a source has both signs of double it yields two different receipts; one may pick a deterministic one to obtain an injection. No canonical orientation of D is needed.

For the positive-pivot receipt there is also direct root recovery. The two selected sites on a D shore are negative for T and share no neighbor among T's five positives: both their physical common neighbors are on the opposite D shore and have T=0. Indeed the negative T shore is independent, so the selected 2×2 has no cross edges; all 20 such selections of the actual 016 board have two common opposite-shore neighbors for each chosen same-shore pair. Those common neighbors are not among the selected opposite pair. Each T negative has exactly two positive neighbors (its own shore is independent). The two sets of positive neighbors are therefore disjoint, and z is the **unique fifth positive**, since it is blind to all four selected sites. This is a check on the physical mask, not an additional multiplicity factor.

## Global, not per-key, triple injection at s=38,c=4

Choose one of the 016 axes D furnished above and one receipt per parallel t=2 edge. The two 121s T,T' must be different by the invoice uniqueness. From the unordered object (D,{T,T'}) one recovers the two real 125 edges. Their midpoints sum to S, identifying the fibre globally. In each recovered fibre there are at most three inverse pairs in all, so there is at most one three-pair fibre per such receipt, with no factor for an additional fourth source, pivot, square, gate or orientation. For a fully literal injection fix a tie rule if there are two eligible axes or pivots. The difference of the two recovered edge midpoints is ±(f_j−f_k), a genuine 022 here because the other axes are a Fano and a 016 at angle four; it is perpendicular to D. The older [mixed-Sidon inverse](https://github.com/mxym/math/commit/03461eee1906) thus applies to this additional physical invoice. None of these arguments presumes a small numerical bound on the stock of all perpendicular 121–016 pairs.
