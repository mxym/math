# A raw norm-28 triple count removes all of N=4,D=380 and D=381 with independent positive shores

**Zhang, Yongxian.** In the rank-38 fourth no-125 entry (both surviving formal supports), the entire N=4,D=380 layer is empty. The D=381 layer with E=0 is empty as well. Here N counts native true 123s, D unoriented true 016s, and E counts the native 123s with an internal positive edge. This is not yet a closure of N=4 or even of D=381 if E=2.

## A physical inequality using nonunit vectors (rank-free in the native station lattice)

Suppose E=0, and write J for the number of native true 123s whose sole negative edge has a positive common neighbor. It is the actual one-edge native-339 price [described here](https://github.com/mxym/math/commit/bda5cbd09e6234c612ee7b33d8ab84af10b3bbe2). For the native **raw** charge-zero norm-28 shell, let T1 (respectively T2) count pairs of a signed raw vector and an unordered set of three vertices on which it takes value exactly +1, with one (respectively two) induced edges. We claim

    T1+2T2 ≥ 264N+20J.

Let Y be one native true 123, with six independent positives P and 17 negatives M. Every positive has six negative neighbors; a negative has 2+its internal negative degree positive neighbors. Consequently M has a single edge xy (the incidence count is 36=34+2). Let j=1 if its unique triangle cap is positive, 0 otherwise. For each p in P form the actual native nonunit raw vector Z=Y−d_p, where d_p=(3I−A)e_p. Its charge is zero and its norm 23+23−2(7+2)=28. It has a unique −2 at p and no +2. Z uniquely recovers p and then Y, and the sign reversals −Z are also all distinct and disjoint from the Zs.

The **+1** vertices of Z are the other five positives A=P minus p and the eight Y-zero neighbors C of p. Inside C there are 1+j_p edges: the fourteen tips of p are seven matched pairs, six tips are negative, and j_p is the number of negative-negative matching edges (0 or 1). Summing j_p over p gives j. The A–C edges, summed over the six roots, number 18: the 15 unordered positive pairs have 30 common-neighbor incidences; the 15 ordinary negatives and two negative-edge endpoints account for 15·1+2·3=21. No positive can be such a common neighbor, so nine incidences have a zero common neighbor, each counted twice by its positive endpoint. Thus the six 13-vertex +1 shores contain in total 24+j internal edges. Each such edge and a third vertex of the same shore determine a triple, giving 11(24+j) edge-triple incidences. There are no triangles in these shores: A is independent, C is a matching, and an edge of C already has p as its unique common neighbor, so it cannot share a triangle with a point of A.

For the reversed sign −Z the +1 vertices are the 11 negatives of Y outside the neighborhood of p. Across the six choices of p their total internal edge count is j: only xy is possible, and among the six positives precisely j see neither endpoint, since the two endpoint positive-neighbor sets have size three each and intersect in j. Each such edge gives nine more triples, with no triangles. Thus the two orientations charge 11(24+j)+9j=264+20j tickets per Y. On a one-edge triple the multiplicity is one, on a two-edge triple it is two. Extra raw vectors cannot reduce the count.

## Original-coordinate contradiction

For the published raw station atlas, T1=49896a1913 and T2=8316a2837. These are **not** unit-only counts. The first atlas key is [T1,C,[-6,86,2,2,3]], the second [T2,C,[-6,72,2,1,2]]; each represents (charge 0, norm 28, evaluations +1,+1,+1) after the standard translations and sign/orbit canonicalization. There are 693·72=49896 unordered one-edge triples, and 99·(91−7)=8316 two-edge triples. The verification code rechecks the atlas labels, their canonicalization and normalization independently, as well as the original 221 affine coordinates.

Write L for the number of unoriented Fano axes. Omitting only nonnegative original-chart summands in the exactly checked certificate gives, at N=4,E=0,

    264N+20J−T1−2T2
       ≥ 320328/637 + (7200/91)(14−L) − (17424/91)(D−380).

This is an affine inequality: the L and D summands are restored from the certificate coefficients, not imposed as unproved bounds. At D=380 the [existing endpoint](https://github.com/mxym/math/commit/2355a11acd013bc4e3f9858a663447acafafe6f6) gives E=0 and L≤14, making the lower bound strictly positive, contrary to the physical upper bound zero.

At D=381,E=0, at least three of the four Y are independent-shore and dark. The [earlier affine prices](https://github.com/mxym/math/commit/474818a3fa5d6d4b4a4183d18c7c1cab2247a580), restoring D−379=2, give U123≤30. At most U123−4≤26 of all Fano/Y pairs are nonperpendicular, so one of the three Y has at least L−8 perpendicular Fanos. The [physical single-field tariff](https://github.com/mxym/math/commit/c80ed22f26d59c6873e2dae3a09c1e9e505ef9af) already fails at L=19. With L≤18, the signed-in-L bound U123≤47893/11334+2·56749/5667+(L−13)854/5667 gives U123≤25. Now one Y has at least L−7 perpendicular Fanos and the same tariff implies L≤17. Hence the displayed lower bound stays positive (even at L=17), again a contradiction. The independently established D=381,E≤2 and evenness leave E=2 there.

The raw input files and hashed parent are as in the [predecessor](https://github.com/mxym/math/commit/2355a11acd013bc4e3f9858a663447acafafe6f6). Run:

    python verify.py source.zip base.py replay.tar.gz joint.b64 H0_directory nine_parent_verify.py


Independent cold replay passed the 38 positive and 57 signed original original-coordinate multipliers and the atlas normalization tests. A separate mathematical check confirmed both signed orientations of the nonunit 028 receipts. Thus D=380 is wholly excluded and D=381 requires E=2 on N=4.
