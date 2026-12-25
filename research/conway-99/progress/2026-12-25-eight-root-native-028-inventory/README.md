# Counting the eight-root configurations through their actual native 028 axes

Zhang, Yongxian

Call an eight-site set H eligible if its closed-neighbor counts are all even. Such a set arises when an actual pair of 444 sets at intersection 26 pays for **two different unsigned exchange-25 supports**: take the union of the two distinct four-root sets from the [physical inverse theorem](https://github.com/mxym/math/commit/3c897dd2ad4a10dbb5c2f125710e95546a090750). The following inventory is for distinct physical H, irrespective of cause, not for signed decorations of H.

Every eligible H gives three true unoriented native 028 axes. Each axis can come from at most two such H. Thus the number of distinct eligible H in the whole graph is at most floor(2U/3), where U is the actual original-native signed-unit 028 line count. The bounds U≤466 or 452 on the designated seven-family rank-38 face consequently give at most 310 or 301 such H, respectively. All geometric bounds before this substitution are rank-free.

## The three axes and how to read the eight points

The [weight-eight equality proof](https://github.com/mxym/math/commit/3c897dd2ad4a10dbb5c2f125710e95546a090750) shows that H induces a perfect matching. More explicitly, at v in H the odd inner degree d leaves 14−d outside neighbors, all requiring a second H neighbor. The other seven H sites have exactly 14−d common-neighbor incidences with v. Equality forces every inner neighbor to have just v in H, and hence every inner degree is one. The 104 exterior edges and 52 pair-codegrees (four adjacent pairs, 24 nonadjacent) show that each exterior site is adjacent to zero or exactly two H sites. Four are the private triangle caps of the edges, with the other 48 coming in pairs indexed by two non-mates. There are 39 sites seeing no H. In fact the partition H, double sites, blind sites is equitable with rows (1,13,0),(2,6,6),(0,8,6): write (I+A)1_H=2·1_(H union double sites) and use A(I+A)=12I+2J.

Assign a common sign to both endpoints of each edge, positive on two matched edges and negative on the other two; write y for this signed vector on H, zero elsewhere. There are three choices modulo negation. Then d=Dy/2, D=3I−A, is integral, neutral, and satisfies Ad=−4d. It is original native: twice d is a sum of signed integer station columns, and 2 is invertible in the original reduction modulo seven. On H, d=y; an exterior site seeing two H points of sign s has d=−s, and other sites vanish. Each shore has four H sites and ten exterior sites (two caps and eight points coming from different edges). Distinct choices give perpendicular axes, since D²=21I−7A+2J and A restricted to H is the matching, hence (Dy)·(Dz)=14 y·z for these neutral edge-constant vectors.

The common support of any two of the three axes consists precisely of the eight roots and four caps: any two distinct matched edges have the same sign in exactly one of the three partitions. The signs of the three d's can be chosen to have constant product on H, and the product at every cap is the opposite. The classes have sizes eight and four so the unordered **unoriented** triple recovers H, independent of sign choices.

## Fixed physical 028: at most two inverse images

Fix one actual d and orient it. Write E,F for the two positive H-edges. Each is an isolated edge component of the positive shore of d: all other positive sites outside H have precisely two negative H neighbors, hence miss both positive edges. Similarly the negative H consists of two complete isolated-edge components of the negative shore.

The two endpoints of E have d-negative neighbors consisting of their common cap c_E and the eight sites Z attached to a root of E and one of F (each endpoint sees four of Z). Their union is exactly nine, since the two endpoints each have 1+4=5 negatives, by the signed eigen-equation. Consequently the eight-set Z is determined by E and d, as is its cap. The same Z is obtained from F. The negative roots are uniquely the complement of ten sites on the negative shore:

    H_negative = negative shore of d minus (Z union {c_E,c_F}).

Here the removed set, not the remaining set, has ten elements. The two caps cannot coincide for any compatible E,F: a cap common to both would see four roots. More generally, two different positive isolated edges with this same Z have different caps even before assuming the two are jointly compatible. Each such edge divides Z into two equally sized sets by its two endpoints (no point other than its cap neighbors both endpoints). For two such edges the four cross-root pairs are nonadjacent and have at most two common neighbors each, while all eight Z sites already contribute eight incidences; each pair therefore has exactly two common neighbors in Z and cannot share a further cap.

If two inverses share E but use F and F' respectively, their negative H subsets are obtained by removing the same Z, c_E and one of the two different caps c_F,c_F'. They meet in **three** sites, impossible for two unions of full isolated edges in one fixed shore. If they use the same E,F, the displayed complement already proves they are identical. Thus each positive edge is spent at most once; the same holds with signs swapped. The known [unconditional bound e≤5](https://github.com/mxym/math/commit/02c9e40ec53d3ed7f9cfe0b67d65585c81a15ca5) on the total edges per shore gives at most two H per d. In fact the cap is floor(min(m_positive,m_negative)/2), where m counts actual isolated-edge components; two different H spending d are disjoint.

## Repeated pairs of genuine 444 sets

Let K be the number of unordered actual 444 pairs supporting **two distinct double** unsigned supports; the [42-site theorem](https://github.com/mxym/math/commit/14617c4a8cd1f318f7f4f37e18d1f6b9ad3adf4a) says this is the last possible multiplicity and only at intersection 26. Each gives an eligible H as above. Fix such an H and one actual 444 Q. Each of the four induced edges of H joins one Q site to one non-Q site, because the matching switches the sign of Q−Q' at roots. The four-root group S must choose one endpoint of each edge, including exactly two members of Q. There are at most three such unordered partitions {S,H minus S}. The unsigned difference of Q and its partner is (I+A)1_S mod 2; complementary choices give the same difference. For each partition Q' is therefore unique, not assumed to exist. It follows that

    2K ≤ 3 times the number of actual (Q,H) with exactly one Q point on each matched edge.

In particular K≤floor(3G_444 floor(2U/3)/2), and of course K cannot exceed the total number of actual intersection-26 pairs. If N is the number of distinct double unsigned supports, then N≤H_26+H_22+K. Neither a fixed H nor a fixed three-axis set is asserted to determine a single Q pair. The seven-family stock used above is the [joint native 028 price](https://github.com/mxym/math/commit/b0a7f2b92ee24f0840d5cd2fcc61dc675b88387a); it is not a bound on all ordinary axes.

Run python3 -B verify.py for the exact counts, field supports, angles, and all allowed root partitions.
