# Marked positive edges: at least ten excess through-incidences

Zhang, Yongxian

Assume rank 38, a genuine 018, and no genuine 020, 024, 026 or 226. All quantities below belong to the same hypothetical graph. Let D be its unoriented ordinary 016 count and g its genuine positive-charge 121 count. Let B be the physical edges that are the positive edge of a genuine 121. For each edge e let r_e count ordinary axes crossing e with opposite signs. Put M=Σ_{e∈B}r_e and X=|{e∈B:r_e>0}|. Then

    M≥482,   X≥152,   M−|B|≥10,   M−5D≥48.

In particular at least **two different** 121-marked physical edges each carry two different ordinary 016 axes, and at least ten unordered pairs of such axes counted with a specified common marked edge are necessary. The latter are not ten distinct pairs after forgetting the edge. At least two ordinary axes each cross at least six marked edges (each has only 32 edges). No claim is made that a marked edge with two axes is impossible.

**Why B has size g/2.** At a physical edge each centered 121 direction consists of a pair of reflected actual 121s. The [complete rank-free two-direction theorem](../2026-12-21-all-rank-two-direction-cap/README.md) says distinct directions there would be orthogonal. Their sum and difference are [signed-unit neutral 024 companions](../2026-12-21-orth121-independent024-price-one/README.md), excluded here. Thus |B|=g/2. This counts directions, not twice that number.

**Tangent calculation.** Each ordinary 016 has 32 support edges, so Σr_e=32D. By the physical edge-overlap accounting in [the no026 pencil price, full physical price section](../2026-12-28-no026-no337-low020-low016/README.md) the total P=Σ binom(r_e,2) is at most C=2b0+b1+b2+2E+9F, where b_j counts the *unoriented* ordinary pairs of absolute product j, E counts actual marked positive edges of true 123, and F counts Fano axes. That section proves the physical price independently of the surrounding no337 application; the j4 term vanishes here because genuine 024 is absent. For each integer j≥1 the tangent binom(r,2)≥jr−j(j+1)/2 applies to the 693−g/2 unmarked edges, giving
     
    M≥32D + (j+1)(g−1386)/4 − C/j.

Alternatively sum the same tangent only over the *nonempty* edges (at most 693−g/2+X); this gives

    X≥g/2−693 + (32jD−C)/binom(j+1,2).

The four supplied certificates use j=6,5,7,6 respectively, subtracting g/2 or 5D for the last two objectives. The quadratic secant for 28≤D≤90 follows from the [verified eight-split reuse prices](../2026-12-31-ordinary-eight-reuse-prices/README.md). It bounds D(D−1)=2Σb_j by (28+90−1)D−28·90. No conditional optimizer is being shared between conclusions.

**At most eight axes through any edge.** Orient every such axis positive at p and negative at q. Each uses three other negative neighbors of p, all among its twelve exclusive tips (the common cap cannot be in either independent shore). If two axes share such a tip, they share q and that tip on the same shore; by the [physical same-shore slot and square multiplicity theorem](../2026-12-31-ordinary-squares90/README.md) their two common caps are on both opposite shores. These caps are determined by q and the tip, and include p. The same theorem shows that three ordinary axes through that square produce a genuine 226, excluded here. Hence each of the twelve tips occurs at most twice and r_e≤8. This is independent of e being 121-marked. Now Σ_{e∈B}max(r_e−1,0)≥M−|B|≥10 forces at least two edges with r_e≥2, and Σ_{e∈B}binom(r_e,2)≥10. Likewise Σ_f max(number of marked edges on f −5,0)≥48 and each summand≤27, proving the two-axis statement.

Every marked co-occupation is in one of two centered-angle classes. The [unconditional single-center abs-product bound](../2026-12-28-121-through-016-universal-three/README.md) gives j≤3, the [single-center angle-one theorem](../2026-12-28-121-through-one-excluded/README.md) uses only the absence of genuine 026, and at j=2 the centered-reflection transfer Y−d_q−f is a neutral field of cost 24. A double would translate below the charge-one minimum 21, so a signed-unit 024 would result. Thus only j=0 or 3 remain; at 3 the same transfer gives a signed-unit 022. We do not assume all raw 026 or 028 fields are unit.

Replay with `python3 -IB verify.py` from a checkout, or the same six optional original-221 source arguments as the preceding price. No optimizer is needed. The four exact objectives are independent lower bounds; local restrictions here are not a full-face exclusion.
