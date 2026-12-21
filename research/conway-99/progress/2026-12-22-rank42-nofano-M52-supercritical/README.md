# M52 forces a supercritical Hoffman component in the no-Fano rank42 palette

Zhang, Yongxian

In the rank42 selected palette {026,125,230}, with no eligible Fano
line and exactly 52 eligible Hoffman 22-cocliques, the graph A_1
joining cocliques that meet in one has a connected component of
adjacency spectral radius greater than two. This does not exclude
the M52 case, which may still have this supercritical component.

In fact the no-gcd-three argument below holds whenever the full
eligible family has M ≥48, has no Fano line and has no supercritical
component, independent of rank or selected palette.

## Common critical occupancy

We use the critical-component setup of commit 149c78e3: the
centered coclique Gram divided by 7 is 2I−A_1+(4/9)J. If no
component is supercritical, the c critical components (spectral
radius 2) have c−1 as the Gram nullity, so c≥M−43. The case c=0 would give full rank M and is impossible here. Their primitive
positive integral Perron vectors, individually normalized to
weight one, give a common station-occupancy vector p. It has
coordinate sum 22 and squared norm 8 (evaluate the pairing
between two distinct critical components, which have all
cross-intersections eight). If g is the greatest common divisor
of the primitive Perron weight sums, then u=gp is an integral
linear combination of eligible coclique indicators by Bezout.
It is integer-valued, with 0≤u≤g. Each critical coclique C
satisfies C·p=8, by the Perron equation with the overlap-one
matrix; and it is supported on the nonzero stations of p,
because all its Perron weights are positive. Every integer
field constructed below from gp, station marks and constants is
in the same fixed maximal extension.

Let n count the vertices in all the critical components.
Their own centered Gram still has rank n−c+1. If the projector
onto the real minus-four eigenspace has station vectors spanning
rank r on sites where the critical indicators have a fixed
value, the affine span dimension of the critical indicators is
at most 44−r (their differences vanish there). Thus n−c≤44−r.
In particular this applies to any zero sites of p, and to all
14 neighbors of a site where p=1. Those 14 station vectors are
independent: their Gram, multiplied by 63, is
27I−9K+J with K a matching matrix. The root station projection
is already in that span since the adjacency acts as −4 on it.

For zero set Z, every station in Z has weighted neighbor sum
4g into u=gp, from (A_G+4I)p=4·1. Accordingly an upper bound d
on the internal degree of Z gives e(Z)≤d|Z|/2. Its scaled station
Gram has diagonal 28 and off diagonals 1 or −8. Cauchy on its
nonzero eigenvalues gives
   r ≥ 784|Z| / (783 + |Z| + 63d).
This is a lower bound on rank, rounded up; no assumed physical
automorphism or reduced dimension beyond the proved projector
rank is used.

## The divisor g cannot be at most three

The conditions sum p=22, squared norm p=8 and integer gp give
g≥3, since p_x²≥p_x/g for the nonnegative grid coordinates.
If g=3, set h=3p−1. It is a charge-3 norm-39 field. The integers
u_x=3p_x have sum 66 and squared sum 72, so either there is one
u_x=3 and no u_x=2, or there are three u_x=2 and no u_x=3.

In the first case h has unique +2 at x. Its 14 neighbors all
have h-value −1, from the field equation. Thus h−D_x is the
negative indicator of a genuine eligible 22-coclique: its
charge is 2 and its norm is 39+23−2(14+6)=22.
It consists of x and 21 zero-occupancy sites. Every critical
coclique contains x and avoids these zero sites, so this
eligible field is adjacent in A_1 to all the critical members,
joining their components. This contradicts c≥M−43≥5.

In the second case h is a true 339 with three positives.
Each critical coclique contains exactly two of those positives:
since it avoids p-zero stations, C·(3p)=24=22+k where k is
its number of positives. In any critical component each of
the three omitted-positive classes has Perron weight 1/3.
Thus every pair of positives belongs to a coclique, making
the three positives independent in the Conway graph.
Each has four h-zero neighbors. Its omitted-positive class
must take all four, and no other class can also take any of
them: that would give the h-zero station occupancy at least
2/3 instead of 1/3. The twelve such zero neighbors are
therefore disjoint. As in the no-critical-triangle theorem,
each class contains six fixed sites and its 16 free sites
must be among the other 48 h-zero sites. Any two in the same
class have free overlap two. Four class members would give
squared multiplicity sum 88 for total 64 on 48 stations,
where the integer minimum is 96. Thus there are at most nine
vertices across all critical components, contradicting c≥5.

## At M52 the remaining divisors are 4, 5 or 6

Now M52 implies c≥9. Some critical component has at most five
vertices. There is no critical triangle by commit 149c78e3.
The only connected simple graphs on at most five vertices
with radius two, apart from the triangle, are C4, C5 and
K1,4 (a short exact check is included). Their primitive
Perron weight sums are respectively 4, 5, 6. Since g≥4 and
g divides each of these sums for a component that occurs, the
only possibilities are g=4,5,6. For g=4 every critical
component has either four vertices (a C4) or at least six,
since neither five-vertex type has Perron total divisible by
4. For g=5 or 6 every critical component has at least five
vertices.

### g=4, no full-occupancy station

Let n_j count stations with u=j. For an edge CD of A_1 within a
critical component the actual vector
    v = 1_C+1_D−2p
has squared norm 46−2·2·16+4·8=14 and is in the real minus-four
space. Every odd coordinate of u forces a half-integer of v, so
there are at most 56 such coordinates. If p never equals one,
the equations sum u=88 and sum u²=128 give n_1+n_3=48+4n_3
and |Z|=31−n_3. Thus n_3≤2 and |Z|≥29. At a zero station,
u≤3 forces at least six nonzero neighbors, hence d≤8. The
projector rank bound gives r≥18, so n−c≤26. This is
incompatible with c≥9 and at least four vertices per component.

### g=4, a full-occupancy station

If p_x=1 then every critical coclique contains x. There is at
most one such site (a critical edge has intersection one).
The same half-integer bound gives n_1+n_3=56+4n_3≤56.
Thus the other stations consist of fourteen with p=1/2,
56 with p=1/4, and 28 with p=0. All the 14 neighbors of x are
among the zeros. The field f=4p−1−D_x is a genuine neutral
norm-28 signed field with positive shore the fourteen half sites
and negative shore the fourteen zero far sites. Indeed 4p−1
has charge 1, squared norm 51 and value 3 at x; shifting by D_x
gives neutral squared norm 51+23−2(21+2)=28, with the described
coordinate values. Its support lies among the nonneighbors of x.

The old neighborhood projection already gives n−c≤30. If c=10
then n=40 and all ten components are C4. If c=9 then n≤39, so
at least eight components are C4, since any non-C4 adds at
least two vertices to the baseline 4c. Larger c is impossible.
For each C4 take v for two consecutive edges. These have
squared norm 14 and are orthogonal: the product of their two
unadjusted sums is 32, and the adjustment by 2p removes it.
Edges taken from different components also have adjusted
product zero, since every cross-coclique intersection is eight.
All these vectors vanish off the 56 quarter sites: the 56
forced half-integers already spend the entire squared norm 14.
Thus at least sixteen orthogonal nonzero minus-four vectors
are supported on the 56 quarter sites.

The station marks on N(x) together with the 28-point support
of f have rank at least 29, so at most fifteen minus-four
dimensions can be supported on those 56 sites. Here is the
exact extra station-rank check. Each far station has a unique
pair of parents among the fourteen neighbors of x: the parents
are in different matching axes, and a given parent pair has at
most one far child since the parents already share x.
For two different far sites i,j let a count common parents and b
count matching parent pairs across their labels. After projecting
out N(x), the Schur complement Gram (in the scale 63) is
diagonal 45/2 and off diagonal 1−9A_ij−q, where
   q = (−10+27a+9b)/8.
This follows directly from
   (27I−9K+J)^(-1)=(3I+K)/72−J/576
and the far-to-old columns 1−9·1_{parents}.

The signed-unit 028 support has E≤76 edges (its two same-sign
shores each have e≤5, and total edges 56+4e, using the true028
shore theorem in [the true028 inverse-stock theorem](../2026-12-22-125-454-native028-inverse-stock/README.md)). Among the support edges,
the sum of a is at most 28: common-parent-capped edges form
a matching in each parent's neighborhood. The sum of b is
at most 28 as well: for a matched parent pair, its cross-label
edges form a matching, since a far neighbor of the first
parent already has that parent as a common neighbor with the
second parent. Thus the summed q on edges is at most
(−10E+1008)/8.

If n_i is the number of support sites having old parent i,
then sum n_i=56, so sum over unordered support pairs of a is
sum binomial(n_i,2)≥84. Since labels are distinct, a≤1.
At most 28 unordered pairs have a=b=1, since each site
has at most two one-parent matching swaps. Thus at least
56 pairs have a=1,b=0. The nonedge-base square (1−q)²
is at most 81/16 in every different-label case, and is only
81/64 for a=1,b=0. Its sum over all 378 unordered pairs is
at most 1701. On an edge the increase from this base is
63+18q, so the total increase is at most
(81/2)E+2268≤5346. The full Schur trace is 630 and its
Frobenius square at most
   28(45/2)²+2(1701+5346)=28269 < 630²/14.
It has rank at least 15. Adding the old rank 14 proves the
claimed station-rank 29 and contradicts sixteen available
quarter-site directions.

### g=5

There is a C5 critical component, whose five indicators sum
to u. A site with occupancy three consumes at least one of
its five A1 edge intersections, occupancy four consumes
three, and occupancy five consumes five. Each edge has
only one intersection site. Therefore n_3+3n_4+5n_5≤5.
Also sum u=110 and sum binomial(u,2)=45, giving
|Z|=34−n_3−3n_4−6n_5≥28. If there is a full-occupancy site,
its neighborhood supplies projector rank 14. Otherwise
u≤4 and a zero site needs at least five nonzero neighbors,
giving d≤9 and projector rank r≥16. In either case n−c≤30,
but c≥9 and minimum component order five require n−c≥36.

### g=6

There is a K1,4 critical component, with Perron weight 2 at
the central coclique and 1 at each of its four leaves.
At a site in the center coclique, write its u-coordinate as
2+r_x, where r_x is its number of leaves. Then sum r_x=4.
If any r_x=4, this is a full-occupancy site, and the
neighborhood rank 14 again suffices. Otherwise
s=sum binomial(r_x,2)≤3. Outside the center, u≤4, its total
is 84, and its total of binomial(u,2) is 48−s (the six
leaf pairs have overlap eight). For those 77 outside
stations sum of (u−1)_+ is 7+|Z|, and binomial(u,2)≤2(u−1)_+.
Hence |Z|≥16. A zero station needs at least four nonzero
neighbors, since u≤6 and its neighbor sum is 24; so d≤10
and r≥9. Thus n−c≤35, contradicting the minimum 36.
