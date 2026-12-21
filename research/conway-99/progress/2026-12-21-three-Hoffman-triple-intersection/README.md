# Three pairwise-eight Hoffman cocliques have triple intersection three or four

Zhang, Yongxian

Let G be any strongly regular graph with parameters (99,14,1,2). If A, B and C are 22-vertex independent sets with all pairwise intersection sizes eight, then the triple intersection size t is either 3 or 4. There is no rank, lattice-membership or marking hypothesis. This is a necessary condition, not an existence claim or an exclusion of either remaining value.

Each vertex outside a 22-coclique has exactly four neighbors in it: 22 attains the Hoffman bound for least eigenvalue −4, and equality puts the centered indicator in its −4 eigenspace. Membership classes with a common membership label have no edges between them. Write T for the triple class, Z for the class in none, S_i for the three singleton classes, and D_i for the three double classes (D_i misses coclique i). They have sizes t, 57−t, 6+t and 8−t, respectively.

## Eliminate t outside {3,4,5}

Between two singleton classes there are exactly 8(t−1) edges. Indeed, each of the 6+t singleton vertices in A alone has four neighbors in B, all in B alone or in B∩C outside A. Each of the latter 8−t vertices contributes four neighbors back to A alone. Thus t≥1.

For two distinct vertices of F=A∩B, both common neighbors belong to S_C or Z. There are in total 2 binom(8,2)=56 such common-neighbor slots over unordered pairs. F sends 4(8−t) edges to S_C and 80+4t to Z. If t=1, the seven S_C vertices each see four of F, consuming 42 slots; the 84 edges to 56 Z vertices use at least 28 more. If t=2, the eight S_C vertices receive 24 edges and consume at least 24 slots (convexity, minimum at all degrees three); the 88 edges to 55 Z vertices use at least 33 more. Both are impossible. The zero-class bounds used here are binom(d,2)≥d−1.

All 14t edges incident with T go to Z. The second binomial moment of the degrees into T is t(t−1), since every pair in T is nonadjacent with two common neighbors. Consequently t(t−1)≥14t−(57−t), i.e. t²−16t+57≥0. Since t≤8, this gives t≤5.

## Eliminate t=5

For z in Z let m(z) be its degree into T. The zero class has 52 vertices, sum m=70 and sum binom(m,2)=20. Thus the sum of binom(m,2)−m+1 is two, so m≤3. Let k count the degree-zero vertices. The multiplicities of degrees 0,1,2,3 are respectively k, 36−3k, 14+3k, 2−k, with 0≤k≤2.

Define r_i(z) to be the degree of z into D_i and d(z)=r_1(z)+r_2(z)+r_3(z). Each D_i has three vertices, sends 30 edges to Z and 12 edges to its corresponding S_i of size 11. Its three unordered pairs have six common-neighbor slots in total, of which at least one is used in S_i. Hence sum_Z binom(r_i,2)≤5. Different D_i,D_j have no cross-edges because they share one membership label; their cross-pairs have both common neighbors in Z because the allowed singleton neighbor classes are disjoint. Hence sum_Z r_i r_j=2·3·3=18. Summing gives sum_Z binom(d,2)≤3·5+3·18=69.

Every T–D_i pair is nonadjacent, and both common neighbors lie in Z. Thus sum_Z m d=3·2·5·3=90=sum_Z d. Put x=sum_{m=0}d. Then sum_{m≥2}d≤x, so sum_{m=1}d≥90−2x. Apply the integer bounds binom(d,2)≥2d−3 on m=1 and binom(d,2)≥4d−10 on m=0, and nonnegativity elsewhere. They give
\[
\sum_Z \binom{d}{2}
\ge 2(90-2x)-3(36-3k)+4x-10k=72-k\ge70.
\]
This contradicts the upper bound 69.

In particular, in the rank-38 terminal six-type face with three native Hoffman cocliques and no singleton intersections, only t=3 or 4 need be considered. This supplements the [exclusion of two or more singleton pairs](../2026-12-21-last-six-H3-no-delta2/README.md).
