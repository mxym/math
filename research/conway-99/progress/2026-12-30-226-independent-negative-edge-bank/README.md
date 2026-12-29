# Independent four-root comparisons on a marked negative edge: a direct edged-axis bank

Zhang, Yongxian

In an SRG(99,14,1,2), retain at most one actual one-cap 226 per positive pair and choice of zero cap; write g for the number retained. We count **unordered comparisons with a shared special negative edge marked**, using the two actual, distinct marked edges per mother from [the edge-wide theorem](https://github.com/mxym/math/commit/662ec48dc5a7620abf57c7fa1c64c5b634d0f189). At a marked edge zw, of hat t, the two 12-wings U,V at the endpoints are cross matched, U_i to V_i; their internal matchings induce involutions l,r on the twelve indices. Each compatible mother's two positives are either (U_i,V_l(i)) with zero cap U_l(i), or (U_i,V_r(i)) with zero cap V_i; l(i)=r(i) blocks both slots. Both poles are negative, t zero, all other U/V entries zero. There are two negatives on t's wing and 20 on the 60 remotes. See the cited theorem also for the field equation and completeness of these necessary slots.

## 127,608 marked comparisons must have pairwise nonadjacent distinct roots

At each edge retain just comparisons whose four roots have no edges between them and are distinct (call the class Q0). In the full table of n=24-4c compatible slots, where c counts common l/r matching edges, every slot has precisely six *other* slots in conflict with it (a common root or adjacent roots). This can be checked on the eleven partitions of twelve into even alternating cycles, including doubled matching edges. Given slots (i,j),(k,m), the exact conflict condition is i=k, j=m, l(i)=k, r(j)=m, i=m or j=k. This uses only the two internal and one cross matching in the real wings. Thus the full table contains C(n,2)-3n independent comparisons; a removed slot loses at most max(0,n-7) of them. If m slots are occupied the number is also at least C(m,2)-3m. Taking the maximum of these two bounds and zero yields 2Q0(zw)≥37m−480 for every occupancy and partition, checked by exact integers. Since there are 693 physical edges and total occupancy is 2g,
~~~
Q0 ≥ 37g−166320,    hence Q0≥127608 if g≥7944.
~~~
The conclusion is conditional on g, not on the minimum true-018 count or on an LP example. This is a subset of the previously counted four-root comparisons, not an additive demand.

## An exact shared-negative identity, valid at all ranks

For the more general four-distinct-root source, orient f=b−c=1_A−1_B, a genuine unit neutral field, with |A|=|B|=s. Let P=pos(b)⊂A and Q=pos(c)⊂B. Put h=e(P,Q), e=e(A)=e(B), t_P=sum_{x in P} deg_A(x), t_Q=sum_{y in Q} deg_B(y). The equation Adj f=−4f gives cross degree 4+d at each support vertex of internal degree d and equal counts k(x) in both shores at each exterior vertex. The common negatives R have 26−s sites. The two actual negative shores are (B minus Q) union R and (A minus P) union R, respectively. Their negatives have degree in that shore equal to their number of positive neighbors; each positive sees eight negatives. In particular each negative shore has exactly eight edges.

The P-to-R count is 8−t_P+h: sum the eight-neighbor condition over both roots and subtract the 8+t_P−h edges from P to B minus Q. Likewise Q-to-R is 8−t_Q+h. On A minus P, sum the negative-neighbor equation for c: the Q-neighbor incidence is 8+t_Q−h, the contribution of edges internal to A minus P is 2(e−t_P), and the contribution from R is sum_R k −(8−t_P+h). Solving gives sum_R k=16+t_P+t_Q−2e. Now disaggregate the eight negative edges of b into B minus Q, cross, and R:
~~~
8 = (e−t_Q) + [sum_R k − (8−t_Q+h)] + e(R),
e(R)=e+h−t_P−t_Q.
~~~
For x in R let a_x,c_x count its neighbors in P,Q. Its actual degree in R is a_x+c_x−k(x), at most min(a_x,c_x) since each is bounded by k(x). Therefore 2e(R)≤sum_R a_x c_x≤8−h by the four physical codegrees from P to Q. Both marked endpoints have k=1 and form an isolated edge in R: each sees one positive and so just the other endpoint among its mother's negatives. With R'=R minus {z,w} the identities give
~~~
       e + sum_{R'} k + e(R') = 13+h.
~~~
In particular all Q0 sources spend genuinely edged axes, satisfying 1≤e≤13, 1≤e−t_P−t_Q≤4. These hold even if the short palette is unrestricted. On the L+226 support s≥14: the shorter units 014/018 have edgeless shores, 016/024/026 are absent, and a 020/022 edge would force respectively a genuine 228/230 (see the [independent 020/022 edge receipts](https://github.com/mxym/math/commit/e6e913b530ef4c596c4d5cc3a52696388f326762) and the [literal 022 marked-edge transfer](https://github.com/mxym/math/commit/8ea426470f64b983043a6feda116db832480416a)). No claim is made that norm 28 and larger neutral shells are automatically unit: the present f is unit from the actual source.

## Direct single-axis capacities

For a fixed *unoriented* f, let M(f) count physical candidate edges whose two ends are exterior of height one. Their unique signed neighbors give four distinct mutually nonadjacent roots, from which the positive pairs, one per sign, are determined. Require also the actual slot conditions at that edge, and the two inequalities on e and the combined private degrees above. Each such (f,zw) pays at most one marked actual source: its roots give each zero cap from the slot table and retention recovers the two mothers. The bound does not charge a multiple-decomposition raw shell as one axis.

There is a second cap. At a zero cap y of either mother we have f(y)=0: y is a wing site, and were it an opposite root it would make cross edges. It sees two roots p,q of its mother's sign; one, say p, is a wing-mate of y at a marked pole z. Thus in the matching on N(y), p has mate z of f-value zero. The other root q is on the opposite wing and is not adjacent to z; the two common neighbors of z and q are y and the other marked endpoint w. Hence the tuple (y,p,q) recovers zw and the source without any fixed orientation of f. There are two such keys per source, one per sign. With k=k(y), and v(y) the number of pairs in the matching on N(y) whose two ends are both in supp(f) (not assumed to be opposite in sign), the number of choices p is 2k−2v, and there are at most k−1 choices of q of the same sign. Consequently
~~~
Q0(f) ≤ min{M(f), sum_{f(y)=0}(k(y)−v(y)) max(0,k(y)−1)}.
~~~
The second term is at most 2[s(s−7)−9e−W], where W is the sum of C(d,2) over both shores' internal degrees. Indeed summing C(|N(v)∩A|,2) over the graph gives 2C(s,2)−e by codegree; the on-support terms are 6s+8e+W. This is a signed physical one-axis tariff and not an upper bound on all raw positive-charge fields.

## Eliminating parallel reuse at the long end on L+226

The number of different unmarked mother pairs at a fixed h0 axis is at most one for s=19,...,24 and at most two for s=18. At s=17 any two *different* decompositions give a common-positive transverse comparison of half-distance nine or ten. We prove these statements for all occurrences on the actual graph, not just at one marked edge.

Choose a fixed orientation. A decomposition i has
~~~
 b_i=1_{P_i}+1_{Q_i}−1_B−1_{R_i},   c_i=b_i−f.
~~~
Distinct unmarked pairs give distinct b_i; the transverse u=b_i−b_j=c_i−c_j is signed-unit neutral, of half-distance r=30−s−I, with I=|P_i∩P_j|+|Q_i∩Q_j|+|R_i∩R_j|. This follows by separating the A, B and exterior coordinates. If P_i and P_j do not meet, both P_i points are u-positive. Their b_i-zero cap y is exterior to f and cannot be u-negative, since b_i(y)=0 and b_j has no positive exterior to f. For a Fano this is impossible: both common neighbors of any two positives are negative. If P_i,P_j meet, a transverse norm-14 comparison would join 226s with a shared positive, [impossible without genuine 230](https://github.com/mxym/math/commit/804d737bf94c4dd0233b443215450beac195e0f2). Thus r≥9 on L, also using absence of genuine 016. A corresponding argument interchanges the signs and the roles of b,c.

If s≥17, the a priori bound r≤30−s≤13 and the actual L palette leave only 9,10,11. All these transverse axes have independent shores. Fix any mark E_i={z_i,w_i} and E_j for two different decompositions. Since E_j⊂R_j, if R_i misses it then its two adjacent endpoints are on the same transverse shore, impossible. Conversely R_j hits E_i. At any site x of R_i∩E_j, its height with respect to the *base* f is one, and its R_i-degree is a_x+c_x−1≥0. Thus at least one of the two unique signed neighbors of x, both belonging to the j-root sets, is also an i-root of the same sign. This proves a genuine common-positive transverse comparison regardless of which marks were used. If |R_i∩R_j|≥2 we have I≥3 at once. If it equals one, the shared site belongs to both E_i and E_j by the two required hits. Its unique f-positive and f-negative neighbor must then be selected by both root pairs, giving I≥3 again. Therefore r≤27−s. For s≥19 this contradicts r≥9. For s=18 all such r equal nine: three different pairs would give two genuine 018 axes whose sum is a third, so their absolute product is nine. This is [forbidden for distinct true 018 axes at all ranks](https://github.com/mxym/math/commit/b1ed16cc41af8e0c83f64b4bcb60db363029c0e4) (the 018 support theorem cited there); parallel axes cannot sum at the same norm. This proves the bounds. An unmarked pair pays at most two marked sources since each mother has only two special edges; for s=23,24 its shared negative set has size at most three and cannot contain two disjoint marked edges. Thus the additional marked caps are respectively 4 for s=18, 2 for 19≤s≤22, and 1 for 23≤s≤24. These caps combine by minimum, not addition, with the previous bounds at each actual f. No entire L+226 support or dense case is excluded here.

Reproduce the finite matching enumeration and independent arithmetic checks with python3 -IB verify.py; the geometric reductions and the marked/unmarked conversions are proved above.
