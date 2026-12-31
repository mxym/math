# Thirteen two-contacts per seven-site pencil imply at most 45 Fano axes

Zhang, Yongxian

In a hypothetical SRG(99,14,1,2) at station rank 38 over F7, the number F of genuine unoriented Fano axes is **at most 45**. With N and T denoting the genuine unoriented 018 and 026 populations, respectively, we also have **T + 12N ≥ 379**. No palette restriction is used. These are necessary conditions, not an exclusion of the rank.

## The local bound

Consider seven different Fano axes passing through one vertex x. Orient all positively at x, and let b_x and h_x count pairs there with absolute product two and four, respectively. By the [fourteen bound](../2026-12-31-rank38-fano-seven-fourteen-376/) only b_x=14 needs testing to prove b_x≤13. The other seven pairs may be either one- or four-contacts. Use the same complete enumeration of graphs on seven labels with at most seven non-two pairs, taking every coloring of these pairs by one and four, then the same mod-seven Gram rank/discriminant test. Retain exactly b_x=14. The four-contacts are [triangle-free](../2026-12-31-fano-four-contact-triangle-free/) and now also [four-cycle-free](../2026-12-31-fano-no-four-cycle/): adjacent vertices have no common neighbor and arbitrary distinct vertices have at most one. Reject a pattern failing either necessary test.

Use the [pinned seven-label generator](../2026-12-31-fano-seven-light-sixteen/) and the matching program from the fourteen bound. The same proof of coverage applies: assign each axis its four tips among fourteen neighbors, pair the tips including the unused ones into disjoint mate pairs, quotient by actual label permutations, and give each axis its private negative matching. Enforce the same [heavy four-pair rule](../2026-12-31-fano-four-no-cheap-edge/) in each physical pass. All deadlines inside the filters are conservative: uncertainty may retain a chart, not discard it. No limit on the generation of the initial domains can return a successful partial count; an overrun aborts the program.

~~~
h_x    Gram   bags    matched    keys    signed   templates   blinds   joint
 0       10      1        148       7         0           0        0       0
 1       97     57       7776     784        64          11        0       0
 2      129    136      21816    6708      2383         163        0       0
 3      277    847     165354   33845     51421        4320       12       0
 4      245   1119     153282   43750    176554       28536      144       0
 5       64    477      37422   11888     51985        5735       17       0
 6       18    160       6334    2318      7148         609       54       0
 7        2     49        921     478      2030          12        0       0
sum     842   2846     393053   99778    291585       39386      227       0
~~~

## A scalar contradiction at F=46

The [previous deficit argument](../2026-12-31-rank38-fano-deficits-46/) gives F≤46. Suppose F=46. Let a,b,h count pairs of axes of absolute products one, two and four, so a+b+h=1035. Let a_i,h_i be the corresponding one- and four-degrees at axis i. Write S_i for its 14-point support, W_i for its 15-point blind set. The intersection table used in that argument is
~~~
product                  1   2   4
|S_i ∩ S_j|              1   2   4
|W_i ∩ S_j|              3   2   2 .
~~~
The last column uses the exclusion of cheap four-pairs. At a vertex write k and w for the numbers of supports and blind sets containing it and d=7−k, so 0≤d≤7 by the [station cap](../2026-12-31-fano-station-seven-cap/). Let
~~~
Σd = 693−14F = 49,    D = Σd²,    U = Σ d·max(0,4−d).
~~~
Since Ak=2F·1+2k−2w for the adjacency matrix A, we get w=4·1−d+Ad/2, in particular Σdw≥U. Summing k on W_i and then on S_i∪W_i gives, respectively,
~~~
Σ_{x∈W_i} d_x = 105 − (90+a_i) = 15−a_i,
Σ_{x∈S_i∪W_i} d_x = 203 − (14+180+2h_i) = 9−2h_i.
~~~
The second identity gives h_i≤4, whence h≤92. The first gives 690−2a≥U. Also Σk²=14F+2a+4b+8h, so D=619−2a+4h. Thus 4h≤71+D−U. We obtain **two lower bounds on the same count**:
~~~
2b = 1451+D−6h ≥ 899+D,
2b ≥ (2689−D+3U)/2.
~~~
On the other hand, let B(k) for k=0,…,7 be
~~~
0, 0, 1, 3, 6, 10, 12, 13.
~~~
These are upper bounds on b_x by the trivial pair count, the [six-axis theorem](../2026-12-31-fano-six-twelve-contacts/) and the local result above. Each two-contact is counted at precisely two stations, so 2b≤Σ B(k). Put L=Σ(13−B(7−d)). Twice the sum of the two lower bounds yields
~~~
4(2b−Σ B(k)) ≥ −661 + D + 3U + 4L ≥ −661 + 14·49 = 25,
~~~
a contradiction. For the last inequality the pointwise surplus
~~~
d²+3d·max(0,4−d)+4(13−B(7−d))−14d
~~~
is 0,0,0,4,0,3,4,3 for d=0,…,7. No partition search is necessary.

## Implications for genuine 026

Now allow any F≤45, write p=binom(F,2) and let n7 count sites with k=7. The same B gives 2b≤28F−n7. At a site with k<7 we have k(7−k)≥k, so
~~~
14F−7n7 ≤ Σ k(7−k) = 2(a−F(F−43)−2h).
~~~
Substitution of b=p−a−h gives 16a+10h≥9F²−275F. Since T≥a+2h by the [026 bank](../2026-12-31-fano-016-026-bank/) with no cheap four-pairs, this yields
~~~
16T ≥ 9F²−275F+22h.
~~~
Keep the earlier constraints from the six-axis theorem:
~~~
T ≥ max(0, 2h, F(F−43)+4h, p−14F+h),
2399T ≥ 1460913 + 292(p−h) − 18600F − 30223N.
~~~
Enumerate 0≤F≤45, 0≤h≤min(p,4F), 0≤N≤37; larger N suffice alone. Taking the least admissible integer T gives minima 345,371,379 of T+10N,T+11N,T+12N. If N=0 and T=379, this relaxation allows only (F,h)=(41,98…100),(42,76…79),(43,54…56),(44,33). No realization is asserted.

Run `python3 -IBu verify.py` from this directory with the two cited source packages as siblings. Optional arguments are the seven-light-sixteen directory and the fourteen-bound match.cpp file. The eight sources are checked by SHA256. Python 3.10+ and GNU C++17 with 128-bit unsigned integers suffice. Run `python3 -IB frontier.py` for the pointwise inequality and integer minima.

