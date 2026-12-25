# A terminal 028 with a junction on just one shore has at most three actual 337 exchanges across all roots

Zhang, Yongxian

On the rank-38 seven-family face 016,020,121,125,127,226,337, fix a real unoriented signed-unit 028 with five edges on either shore, one P3 junction on one shore, none on the other. There are **at most three unordered common-positive radius-fourteen 337 exchanges on this line across the entire graph**, down from four. Roots may differ. This excludes four simultaneous records, not the axis itself or all cases on the face.

## Global distance domain of four records

Use the [terminal 121 transform](https://github.com/mxym/math/commit/02c9e40ec53d3ed7f9cfe0b67d65585c81a15ca5): on both shores its charge-(+11 sum) field c has value 1−k at inner degree k. On the 71 exterior stations V it is c=x+2−t, where t is the common signed-shore height and x consists of two positives and 21 negatives. Each record has a different x, and differences among records agree for their 337, x and c representatives. Each c has sixteen independent positive stations and five negative ones. Here the common shore part has nine positive isolates and one negative junction, leaving seven positive and four negative stations on V.

Let X be the five isolates on the junction shore, Y the four on the matching shore, and a the number of Y neighbors of the junction. The [common projected squared radius bound](https://github.com/mxym/math/commit/8cf4c8f8bd10cf2ef86e3c2c3ce04c1b0493ba91) V(a) in verify.py uses this actual a instead of maximizing over it. In the notation there, s=1,u=0, the two shore w-square contributions are at least a²+bal(8,16−a) and bal(10,20). Here bal is the least sum of n integral squares of prescribed total. In particular V(a)≤22209/3320. Four equal-projection records have six half squared distances r satisfying sum r≤8V(a)≤53 and each r≤2V(a)<14. These bounds use the same sphere for all records on this f.

Neutral minimum 14 and absent 018,024 leave r in {7,8,10,11,13}; at squared norm at most 24 a neutral field cannot have an absolute double, as its signed station translate would have charge-one norm below 21. There is [at most one Fano line](https://github.com/mxym/math/commit/a00dc81a96d0fcedc78604fb3ce306c58bd49415), hence at most one radius-seven edge in this four-record family. Indeed repeated use of that line on a sphere would give disjoint parallel edges; orienting them equally, the starting vertices differ by a nonzero perpendicular vector of half squared distance ≥7. A long diagonal would then have r≥14, impossible. Write red for seven, blue for eight. No two red endpoints have a common blue neighbor since the resulting two 016s would have product nine. No blue edge has two common blue neighbors, by the actual 016 product-eight matching at a fixed input; see the [physical short-neighbor test](https://github.com/mxym/math/commit/8cf4c8f8bd10cf2ef86e3c2c3ce04c1b0493ba91).

In particular thirteen is impossible among four records. Without a red edge the other five distances must all be eight by sum≤53, giving the forbidden blue diamond. With a red edge, the remaining four are all blue since even one ten costs at least 54. In K4 with only two nonblue pairs the two endpoints of the red pair then have a common blue neighbor. This rules out r=13 even if its difference would be nonunit.

We retain all four-site distance matrices with the four remaining radii satisfying sum r≤8V(a), the red cap, and the red/blue restrictions above. Up to all 24 index permutations the respective counts for a=0,1,2,3,4 are 0,0,0,2,13. No four-cycle 024 test and no restriction on whether the original positive pairs coincide are needed.

## Complete exterior columns for all four actual fields

Every surviving pair difference has norm≤22 and is signed unit. No two c values at one station are opposite, nor are two x values. On V the common signed intersection of c_i,c_j has size 21−r−10=11−r and that of x_i,x_j has size 23−r. Sum (t−1)(t−2)/2=3 and t≤4. For height populations n_j we have n0+n3+3n4=3 and n1=22−2n0+n3+2n4. At a zero-height site every c is positive. Thus r≤11−n0 for every pair. If n0≥2 all six pairs must be red or blue, impossible by the previous relations. The possibilities (n0,n4)=(0,0),(1,0),(0,1), with the size-intersection check, give 39 full strata over the 15 distance matrices with a.

Put s=d_X and u=d_Y on the exterior. Both are bounded by t. Since the unique junction sees a of the four sites in Y, an arbitrary exterior vertex sees at most 4−a+2 of Y, by the whole graph's common-neighbor bound. At each station, choose an arbitrary same-sign subset of the four named c values, including the empty subset, then compute each x=c+t−2. Require x to be signed unit or zero and without opposing signs there. If any c is positive require s=u=0, since X,Y are independent positives of this c.

The exact rows for the site columns, besides the five populations and the six pairwise inner products of each set of fields, are as follows:

- Sum s=50, sum u=40, sum su=40, sum ts=100, sum tu=80−a. These follow from A²=12I−A+2J: the cross X–Y height product has no contribution on either shore; the height t times the isolate height is obtained by subtracting the 20 or 16 incidences on the opposite shore, each originally weighted five there, plus a from its junction when present.
- Sum s²≤70 since the total squared height of the five isolates is 110 and their opposite ten leaf sites receive 20 incidences. Sum u²≤80−a²−bal(8,16−a) by the corresponding identity for four isolates.
- For each individual c count seven positives and four negatives on V and its x count two positives and 21 negatives. The individual sum of s over its exterior negatives is ten, the sum of u is 8−a, by the exactly two negative neighbors at each positive isolate.
- For each named pair its c-product and x-product sums on V are respectively 11−r and 23−r, as above.

Nonnegative numbers of actual stations cannot meet these rows. For each of the 39 strata the checker evaluates a separate integer price, nonnegative on every regenerated station column, nonnegative on the two upper-bound coefficients, and strictly negative on the right hand side. No optimizer or precomputed station sample is used by the independent verifier. Run `python3 -B verify.py` (Python standard library).
