# The double-junction terminal 028 has at most two actual exchanges across all positive pairs

Zhang, Yongxian

On the rank-38 seven-family face 016,020,121,125,127,226,337, fix a physical unoriented signed-unit 028 whose two 14-site shores each consist of one P3, three K2s and five isolates. The entire graph has **at most two unordered common-positive radius-fourteen 337 exchanges with this difference**. The old bound from real projection was three; the other two terminal shore patterns are not excluded by this note. The bound neither counts possible graphs nor presupposes existence of a record.

## Why three records must be a monochromatic 016 triangle

Use the [terminal transfer](https://github.com/mxym/math/commit/02c9e40ec53d3ed7f9cfe0b67d65585c81a15ca5) and [junction-shape theorem](https://github.com/mxym/math/commit/8d1d62d875340f2e2c2cfde8c10696f8ef29d793). Each unordered exchange has an exterior field x with two positive and 21 negative sites, and a genuine 121 c in the orientation of positive total charge: sixteen independent positives and five negatives. On both shores c=1−k at inner degree k; on the 71 exterior sites V, c=x+2−t with t the common height into either shore. Consequently an exterior c has six positives and three negatives. The 028 and c reconstruct the entire exchange independent of the order of the endpoints. Differences between records are the same for x, the chosen source 337, and c.

In this J=2 case the [common-projection squared radius](https://github.com/mxym/math/commit/8cf4c8f8bd10cf2ef86e3c2c3ce04c1b0493ba91) is at most 97980/16411. The squared difference of any two records is thus at most four times this fraction, strictly below 24. A neutral integer field of such a norm is signed unit (a double shifted by its same-sign station would give charge-one cost strictly below 21). The two c fields therefore have no opposite signs at any coordinate; the same holds for their x fields. Their fixed shore contribution to their inner product is the ten common positive isolates and the two common negative junctions. Therefore their half squared distance r=21−c·c' is at most 9. The neutral minimum and absent true 018 leave only 7 and 8.

At most [one unoriented genuine Fano line](https://github.com/mxym/math/commit/a00dc81a96d0fcedc78604fb3ce306c58bd49415) exists on this face. Two radius-seven edges of a triangle cannot represent the same line: a sphere meets a line in at most two points. A triangle with one radius seven and two radii eight would give two actual 016 differences of product 8+8−7=9, above the [maximum eight](../2026-12-21-norm16-long-sum-and-unit028-marks.md). Hence for any three records all radii must equal 8. Each pair of their exterior c-supports meets in exactly one site, with equal signs (21−8−12=1). Each pair of x-supports meets in 23−8=15 sites, also with equal signs.

## Sixty finite moment exclusions

Let X,Y be the five isolates on the two shores; let a count the X-neighbors of the opposite junction, b the Y-neighbors of the other junction. Reverse the sign shores if needed so 0≤a≤b≤5. The joint ten isolates are independent because they are all c-positive. Put s=d_X and u=d_Y on V. The terminal height identity is sum binom(t−1,2)=2 (polynomial binomial). Since x and c are units, t≤4; height four would already cost three so t≤3. If n0,n3 are the extreme populations, n0+n3=2 and the height-one count is 22−2n0+n3 from sum t=120. At t=0 all three c are positive, so n0≤1.

At an exterior site record g, the sum of the three c values. As the signs never oppose, the multiset consists of |g| copies of sign(g) with zeros elsewhere. Its three x values are the c values plus t−2. Write H,L for the positive and negative c multiplicities; p,m for the positive and negative x multiplicities. At a positive c site we must have s+u=0. Because each pair of c supports meets once outside, either all three meet at one exterior site and there are no sites of multiplicity two, or there is no triple and there are three sites of multiplicity two. Write h=1 or 0 for these alternatives.

The outer site counts are nonnegative. In addition to the four height populations, the constraints used are (sums below are over V):

- sum s=sum u=50, since each isolate has ten exterior neighbors. Sum su=50 by A²=12I−A+2J, X,Y independent, and no shore site sees both X and Y.
- Sum ts=100−a and sum tu=100−b. Indeed (A1_S)·(A1_X)=200 for the shore S containing X. On the opposite shore the core contributes 5 times the 20 X-incidences plus a, while the isolates contribute nothing. The identity with sides reversed is identical.
- Sum s²≤110−a²−bal(8,20−a), and the corresponding b-inequality for sum u². The total squared height of the five independent sites is 110. Only the opposite junction and eight degree-one sites contribute in the shores, with integral heights a and a combined 20−a. Here bal(n,k) is the minimum sum of n integer squares at total k.
- Sum H=18, sum L=9, sum [|g|=3]=h, and sum (binom(H,2)+binom(L,2))=3. Sum p=6, sum m=63, and sum (binom(p,2)+binom(m,2))=45.
- Sum Ls=30−3a and sum Lu=30−3b. A positive station of any genuine c has exactly two c-negative neighbors, by Ac=2·1−4c and independence of the positive shore. Of ten incidences from X, precisely a are spent on the opposite junction, and no other c-negative is on a shore adjacent to X. Sum over the three actual c's, retaining multiplicities.

If b≤4 there are 15 pairs (a,b), two possibilities for n0, and two for h. For each of these **60** strata, verify.py regenerates every possible integer (t,s,u,g) site column. The certificate is an integer linear combination of displayed rows with nonnegative coefficients on the two upper bounds, nonnegative value on every possible site column, and strictly negative value on the right hand side. This rules out a nonnegative distribution even over the reals; no integrality rounding or optimizer is needed by the verifier.

## The five-neighbor junction contradiction

This final argument directly covers **all** b=5 cases, without any numerical certificate. Orient so its opposite five isolates are Y. Every pair of those isolates already has the same junction j as one common neighbor. The eight other adjacent-shore degree-one sites meet Y a total of 15 times, therefore consume at least seven more pair incidences. At most 10−7=3 exterior sites can see a pair from Y, since each pair has just two common neighbors. Each exterior site sees at most two Y points (jointly with j).

For each c, every vertex of Y sees j as a c-negative and must see exactly one further c-negative, necessarily exterior. Its three exterior c-negatives must therefore split these five incidences as 2,2,1. Each record uses a pair of the at most three exterior sites seeing two Y points. Different records choose distinct pairs, since their exterior c supports meet at most once. Three records would thus choose all three pairs of exactly three sites. Whenever two of these sites are chosen together their two Y-neighbors are disjoint, since a Y vertex cannot take two additional negatives. The three two-subsets of Y must therefore be pairwise disjoint, impossible on five vertices.

Run `python3 -B verify.py` using only the standard library. Scope: the physical double-junction terminal axis on the stated seven-family face; not the whole face or rank.
