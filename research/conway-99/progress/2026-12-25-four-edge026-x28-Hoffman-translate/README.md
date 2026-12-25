# A 16-point Hoffman translate for a true 026: the entire matching e=4 class has X at most 28

Author: Zhang, Yongxian. This is a necessary condition for a Conway (99,14,1,2) graph, not a proof of nonexistence.

## All-rank result: no enumeration or missing marker required

Let A be the adjacency matrix, D=3I-A, d_i its i-th column. Let u be a signed-unit integral vector with Au=-4u and sum zero, supported on two 13-point shores P and N. Assume **each shore induces four disjoint edges plus five isolated vertices**. This is the e=4 shore shape, in particular in the absence of 337; no absence is needed in the argument once the shape is specified. E is the set of the 16 matched endpoints, and X counts cross-shore edges with both ends in E. A site of u has exactly its own-shore degree plus four opposite-shore neighbors. Thus an endpoint has five opposite neighbors, and a singleton has four. For any site i of u let t_i count its opposite-shore neighbors belonging to E. In each shore the eight endpoints have sum of t_i equal to X, and the five singletons have sum 40-X (count from the eight endpoints in the OTHER shore).

Set g=D 1_E+2 * 1. This is an integral field of charge -2: for a charge-a field f we use (A+4I)f=-2a * 1, sum f=-11a and d_i.f=7f_i+2a. Indeed A^2=12I-A+2J, D^2=21I-7A+2J. Hence sum g=22 and
[
             g^2=540-14e(E)=428-14X.
]
Here e(E)=8+X; D1_E has sum -176 and square 21(16)+2(16)^2-14e(E). Also g.u=7(1_E.u)=0.
At endpoints g_i=4-t_i, at singletons g_i=2-t_i, and at a zero z of u, g_z=2-w_z with w_z=|N(z) intersect E|. Every integer has square at least itself, so X<=29. If X=29 then g^2=sum g, forcing g_i in {0,1} everywhere. But in each shore the five singletons have sum t_i=11: some t_i>=3, giving g_i<0. **Therefore X<=28**. The older [510-core calculation](https://github.com/mxym/math/commit/25dda46318c3a1e7b74fddfc4236558b540d4953) concerned a smaller equality-of-root-count class and needed no role in this argument.

## Extremal survivor X=28: exact exterior defect six

Write S=P union N and b_i=t_i+1_{i in E} for i in S. There are 73 exterior zeros. Their counts satisfy sum w=16(14-6)=128 and
[
 sum_z w_z^2=1_E^T A^2 1_E-sum_{i\in S}b_i^2=688-2X-sum_{i\in S}b_i^2 .
]
At X=28 the least per-shore sum of the eight (1+t)^2 is 164 (four t=3 and four t=4), and the least sum of the five singleton t^2 is 30 (three t=2 and two t=3); this is the integer balancing inequality. Let delta=sum_{i in S} b_i^2-388. It is nonnegative and even. Exact reconciliation gives
[
             \delta + \sum_z(w_z-1)(w_z-2)=6 .
]
Thus at most three exterior vertices have w outside {1,2}; w<=4; a vertex with w=4 uses the full deficit, while w=0 or 3 costs two. This also constrains the within-shore distributions, not only the exterior counts. No distribution realizing the relaxation is asserted to come from a graph.

## Actual fields at X=28 and their inverse prices

For this paragraph all charges and norms refer to actual **integer fields on the 99 physical vertices**, not merely a residue-shell count. Here g^2=36 and g.u=0. Its entries have absolute value <=2: if g_i>=3 then g-d_i has charge -3 and square <=25<33, impossible by its sum; if g_i<=-3, g+d_i has charge -1 and square <=9<11. For finite native labels use the same rank-38 reduced space as the [physical parity ledger](https://github.com/mxym/math/commit/a4608c5d8dc2fd8e4d8e76914bfc75825bcff5aa): native means neutral residue zero, and a nonzero native neutral vector has norm at least 28. Charge-a station congruence means f-a d_j native, independent of j. For this definition one may equivalently test products against all neutral integral fields modulo seven (reduction by the radical). Indeed g+2d_j=sum_{i in E}(d_i-d_j)+2(9d_j+1) is neutral native: d_i.v=7v_i for neutral v and v.1=0. Hence g is an actual station-congruent 236 up to sign, and the following are actual stock restrictions.

* If g_i=2, B=d_i-g is a station-congruent charge +3, norm 39, field with B_i=1. Each such B has at most three positive-unit positions, because sum_j B_j(B_j+1)/2=(39-33)/2=3. Given B,i the field g is recovered. Thus there are at most 3 C339 positive-double flags **over distinct g**.
* If g_i=-2, b=-g-d_i is a station-congruent charge +1, norm 23 field with b_i=-1. An actual such b is either d_j or true signed-unit: a positive double gives b-d_j native neutral of square 14, impossible; a positive triple gives b=d_j and larger values are impossible. A negative double gives b+d_j of square 22, necessarily a negative indicator, impossible at j where b_j+3=1. A value at most -3 is impossible by the sum bound on b+d_j. In the signed-unit class there are precisely 17 negative sites, since its sum is -11 and norm 23. If b=d_j then i is one of the 14 neighbors of j and g=-d_i-d_j; this field has negative doubles exactly i,j and a positive double precisely at their unique common neighbor. There are 693 adjacent unordered pairs. Thus the number of negative-double flags over distinct g is at most 17(C123-99)+1386. Here C123, C339 count distinct positively charged actual station-congruent fields. In this station case i,j cannot be endpoints since endpoint t_i<=5 and g_i>=-1; D1_{E union {i,j}}=-2 * 1, giving an actual induced 5-regular 18-set with two neighbors at every outside site.
* If in one g both g_i=2 and g_z=-2 with i,z nonadjacent, the translate g+d_z-d_i has sum and square both 22; it is a true positive 22-set of charge -2 in the same congruence. This uses (d_z-d_i)^2=42 for nonneighbors and g.(d_z-d_i)=-28. With no such 222 **all opposite-sign double pairs in g must be adjacent**.
* If there is no double, g has exactly 29 positive and 7 negative sites. Each shore of u has sum of singleton t_i equal to 12 with each t_i in {1,2,3}, so at least two of its five singletons have t_i=3, hence are negative in g. In particular at least four of its seven negatives must be original u singletons. An exterior zero seeing no support of u gives w=0, impossible in this unit case.

None of these inverse prices bounds the number of different u or E yielding the same g. X=28 and lower are open; in particular the full e=4 minimum-root class, the four-absence face, and rank 38 are not excluded. The accompanying zero-dependency checker recomputes the scalar identities, exact extremal distributions and inverse mass arithmetic; the graph-level implications are proved above.
