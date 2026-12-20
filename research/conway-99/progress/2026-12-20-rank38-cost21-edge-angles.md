# Same-edge cost-21 reflection pairs must be orthogonal on the {018,024,121} face

Zhang, Yongxian · 2026-12-20

**Strengthening:** [The two nonzero angle exclusions are unconditional](2026-12-20-rank38-cost21-unconditional-angles.md). In the orthogonality conclusion, absence of 026 is unnecessary.

Assume selected unit types 016,020,026,125 vanish. (Raw neutral norm 26
is **not** assumed absent.) At any graph edge carrying two distinct
cost-21 reflection pairs, their centered directions z,w are orthogonal.
They differ in exactly three of their six binary wing choices and their
two extra six-cycles are vertex-disjoint. This is a necessary condition,
not a contradiction for every double edge.

We use the [physical-edge parity theorem](https://github.com/mxym/math/blob/main/research/conway-99/unpublished-neighbor-sieve/shared-norm-18/cost21-edge-parity.md)
and the [six-cycle description](https://github.com/mxym/math/blob/main/research/conway-99/unpublished-neighbor-sieve/shared-norm-18/cost21-cycle-edge-cap.md).
Here d_i=(3I−A)e_i, e=pq is the common positive edge and
z=u−(d_p+d_q)/2; reflection interchanges z and −z.
Each direction is half-integral on the two 12-point wings X,Y of the
endpoints and integral elsewhere; it is zero on the edge and its common
neighbor. Its six nonzero far sites are two signed triples. In each
marking the two triples form K3,3 minus a matching. The six negative wing
vertices in X choose one vertex from each of six mate edges, and their
cross mates in Y have opposite signs. Each far positive has exactly
two wing neighbors in each of X and Y, all in the negative color of that
marking (and conversely under reflection). Every negative wing vertex
has exactly one far positive neighbor. Indeed it sees its positive endpoint
and just one of the three other positives, since every negative of u has
two positive neighbors.

Orient z,w so d=z·w≥0. Writing k for their wing-bit distance, the parity
theorem leaves (d,k)=(0,3),(1,3),(5,1). All common nonzero far sites have
matching signs and their number is h=d−6+2k. In each nonzero-angle case
there is one such site; by simultaneously changing both signs let it be v,
positive in both markings.

**The angle five is impossible.** The difference z−w is a norm-14 Fano
field. The far negatives of z are not in the support of w, so they are
all negative in this Fano. The common far positive v is outside the Fano
but it sees two of the three far negatives of z, by the six-cycle.
This is impossible: in the 7+7 four-regular bipartite Fano support all
same-side pairs have both common neighbors in the other shore, so an
exterior site sees at most one of each sign.

**The angle one is impossible.** The field t=z+w is integral of norm
26, is 2 at v, and c=d_v−t is a true charge-one cost-21 field:
c²=23+26−2·14=21. For k=3 there are three wing sites of both-negative
color on each wing. The vertex v sees two of these three in each wing.
Let x∈X,y∈Y be the two omitted sites. In each of the two six-cycles
there is also a unique far negative not adjacent to v; call them m_z,m_w.
Examining coordinates gives

    P_c={v,x,y,m_z,m_w};
    N_c={the six both-positive wing sites}
        ∪ {the four exclusive far positives}
        ∪ {the six still unlisted neighbors of v}.

The displayed sets are disjoint. In fact v has four negative-wing
neighbors and four far negatives, and has zero c-value on all eight;
its other six neighbors have t-value zero and c-value −1.
It has no neighbor among the other four positives of c. Likewise x
does not see v or y (the latter was negative with x in both uncentered
original markings), nor m_z or m_w (negative with x in one of those
markings). Thus v,x are both isolated within P_c.

Every isolated positive in a cost-21 marking has six negative neighbors.
The only both-positive wing sites adjacent to x are its wing mate and its
cross mate. Among four exclusive far positives, x sees exactly two,
one for each original marking; it does not see v and the two remaining
positive triples are otherwise disjoint. Thus x must see two of the last
six negatives of c. But these six are precisely the negative neighbors of
v, and two **isolated** cost-21 positives have exactly **one** common
negative. For completeness, the unique positive edge has its seven
negative-neighbor pair slots saturated at each endpoint: one at the
other endpoint and two at each isolated positive. Each of the three
isolated positives has six negative neighbors, and each negative sees
two positives; hence for any one isolated positive its pair
multiplicities with the other two sum to two. The three such equations
give multiplicity one on each of the three pairs. Contradiction.

**Rank-38 application.** On the selected support contained in
{018,024,121}, all the initial vanishing hypotheses hold. The existing
physical-edge count gives N18 in [10080,12320], U121≥1542, and at most
two reflection pairs on each of 693 edges. At least 1542/2−693=78
edges must therefore carry two pairs. All are of the surviving
(d,k)=(0,3) type. No existence is claimed for such an edge.
