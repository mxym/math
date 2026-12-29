# An exact fixed-Hoffman parity test for marked 018 lines

Zhang, Yongxian

Let C be any physical Hoffman coclique of size 22 in a hypothetical (99,14,1,2) graph. At all ranks, for each 0≤t≤3 there is a bijection, commuting with negation, between

1. genuine oriented 018s f with f(C)=0 having t positive and t negative marked sites in C; and
2. neutral integer fields H of squared norm 72−14t whose restriction c to C is signed-unit with t sites of each sign, and satisfying the binary test H ≡ (I+A)1_T (mod 2), where T=supp(c).

Extend c by zero off C, and put D_c=(3I−A)c. The two inverse maps are H=D_c−2f and f=(D_c−H)/2. In particular this is an *actual* 044 or 030 receipt rather than an estimate based on a whole shell; C is fixed throughout. For t=2, H has at most two doubled coordinates, and their number is exactly 2−m3−2m4, where m_i counts exterior sites with i neighbors in T. For t=3 it is a genuine 030; the 6-set T meets each exterior block in at most two sites. Each such uncolored T supports **at most one unoriented** f, with no angular hypothesis, at any rank.

## Fields and multiplicities

A true 018 is a signed unit vector with equal nine-site independent shores, each support site having four neighbors on the opposite shore (the [018 support theorem](../2026-12-25-all-rank-018-slot-and-support/README.md)). Each nonzero neutral integer field of norm 18 is unit: a double corrected by its station gives a charge-one vector of squared norm ≤13<21. Every exterior site sees four sites of C and each C-pair has two common exterior neighbors. These 77 blocks are a 2-(22,4,2) design. No two blocks share three sites (exterior codegree at most two). If t≥4, two marked same-shore sites would have four neighbors apiece on at most five exterior opposite-shore sites, giving at least three common neighbors. Thus the four cases are exhaustive.

The station columns have Gram entries 23 on the diagonal, −5 on an edge and 2 on a nonedge. Their pairing with a neutral field y is 7y(x), and sum(c)=0. Therefore D_c is neutral, (D_c)|C=3c, D_c squared = 21||c||²=42t. Both f and every candidate H pair with D_c to 14t. Hence H squared = 42t+72−56t, and the reverse map, integral precisely by the displayed parity, has squared norm (42t+72−14t−28t)/4=18. Its restriction is c, regardless of whether C is native. All four maps are injective even before counting unoriented lines.

## The four- and six-point marks

Suppose t=2. At an exterior f-positive site only the two negative marks can be neighbors; if i=0,1,2 of them occur, H=i−2. The reversed statement holds for an exterior f-negative site. At exterior f-zero sites H is the difference of two integers in [0,2]. Thus ||H||∞≤2. Among its 99 entries, odd sites are exactly the marked sites and the exterior blocks of odd T intersection. From the replication and pair counts,
~~~
sum_i i m_i=14s,       sum_i binom(i,2)m_i=2 binom(s,2),       s=|T|.
#{exterior odd sites} = 14s−4 binom(s,2)+4m3+8m4.
~~~
For s=4 this makes the total number of odd entries 36+4m3+8m4. Subtract from 44 and divide by four. In particular the double-free case is exactly m3+2m4=2, not an automatic purity assumption. For t=1 the same calculation gives exactly eight doubles, four of each sign: exactly four exterior sites of each shore miss the opposite marked site and no off-support site can give a double. For t=0, H=−2f.

For t=3 the remaining six sites on either shore are all exterior. For the three opposite marks, their three four-neighborhoods in those six meet pairwise in at most two places. Their three complementary pairs are therefore disjoint, so each exterior support site sees exactly two opposite marks. Every pair on a marked shore thus has both common neighbors already in the opposite support. An exterior zero therefore sees at most one mark of each sign; in particular every exterior block meets T in at most two sites. The 77 intersection sizes 0,1,2 occur 23,24,30 times. H is zero on all 12 exterior support sites, and at an exterior zero is zero unless precisely one mark s is seen, when its value is −c(s). Each s lies on ten two-mark blocks (each of five other marks occurs twice), so it has precisely four singleton blocks. The H-support splits into six disjoint five-site groups, one for each marked site with its four singleton neighbors.

If two unorientated 018s had the same T, identical colors up to reversal give identical H up to reversal and hence identical f. Otherwise orient both so that precisely two marks change color; this is always possible for two bipartitions 3+3 of the same six sites. The difference of the H vectors divided by two is then a nonzero signed-unit neutral field supported on just ten sites. This contradicts the neutral minimum 14. Equivalently, a first nonzero mark after the subtraction has only 5 sites on either shore. This part does not assume that angle 6 or 9 between genuine 018s is absent.

## Inventory consequence

In the rank-38 native J=1 no-016/020/024/genuine-026/226 case, let H_t count unordered actual H lines satisfying the specified norm, C-marks and parity; the fixed C is globally unique among native anchors. By the [fixed-C native price](https://github.com/mxym/math/commit/f50e619d3b728c2d8ebbd47bbdb3c793085a63d6) and the bijection,
~~~
H_2 − H_0 ≥244,        H_2 − H_0 + 2H_3 ≥1182.
~~~
Thus at least 244 genuinely distinct marked 044 directions of the above at-most-two-double shape are required. This is not an upper bound on the whole 044 shell or a J=1 exclusion.

Run python3 -IB verify.py for the finite weight, local multiplicity, norm and coloring checks. No graph is assumed to have been found.
