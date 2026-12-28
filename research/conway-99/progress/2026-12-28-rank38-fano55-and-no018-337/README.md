# At most 55 Fano lines in rank 38 and at least 4,216 actual 337s without 018

Zhang, Yongxian

All results here are necessary conditions on a single rank-38 Conway candidate. They require no automorphisms. In particular genuine 026 is allowed.

Count unoriented Fano, ordinary 016, genuine 018 and genuine 026 lines by F,D,N,T respectively. For positive-charge fields let B=G337, Z=G335, g=G121, U and V count genuine 228 and 230. Let E sum the number of edges on one shore over the T axes. Both shores give the same count.

**Without 018**, at least 4,216 genuine 337s are necessary. The zero-337 part of this branch is eliminated. More generally the following bounds hold simultaneously.

| Quantity | Lower bound when N=0 | Add to the quantity when N is unrestricted |
|---|---:|---:|
| B | 4,216 | 25N |
| B+T | 66,482 | 50N |
| 2B+T | 90,039 | 50N |
| B+2T | 85,861 | 100N |
| B−Z | 1,838 | 55N |
| B+U | 19,844 | 60N |
| B+V | 18,430 | 40N |
| 4B+E | 38,971 | 300N |
| T+g | 1,238 | 10N |

The last column means that, for example, 2B+T+50N≥90,039 on the entire rank. An additional exact inequality is

    27,171,923 B + 485,899,261 N ≥ 106,232,522,352.

Thus B=0 forces at least 219 unoriented 018s. At the other end, if N=0 and B=4,216, then T≥81,607 by the third row. No positive-B family is asserted to exist, and the full no-018 branch remains open.

## Fano support and blind sites together

For a Fano line i write S_i for its 14 support sites and W_i for the 15 sites with no neighbor in S_i. Let H_i be their disjoint union. The [physical intersection table](../2026-12-20-norm14-all-intersect-orthogonal-ten.md) and [exclusion of orthogonal Fanos](../2026-12-24-no-orthogonal-fano/) give the following unordered pair counts. Here k is the absolute ordinary product and u counts blind intersections in either direction.

| Pair count | k = size of S_i ∩ S_j | u = size of W_i ∩ S_j | size of H_i ∩ S_j |
|---|---:|---:|---:|
| a | 1 | 3 | 4 |
| b | 2 | 2 | 4 |
| c | 4 | 0 | 4 |
| d | 4 | 2 | 6 |

At x put t_x equal to the number of supports there, w_x the number of blind sets there, and δ_x=8−t_x. The [eight-per-site theorem](../2026-12-24-rank38-eight-and-fiftysix/) gives δ_x≥0. For fixed i let d_i be the number of pairs of the last type at i. Sum the other supports on H_i. The capacity is 14·7+15·8=218, so

    Σ_(x in H_i) δ_x = 218−4(F−1)−2d_i.

This proves **F≤55** even before using integrality of the individual deficits.

## Equality at 55

Assume F=55. Then Σδ=22 and each H_i has deficit at most two. Every vertex in any H_i has δ≤2. Every vertex in none has t=w=0 and δ=8. The support degrees of one Fano are 4 on its support, 0 on its blind set, and 2 elsewhere. Therefore for the adjacency matrix A,

    w = F·1 + t − At/2,     t+w = 15·1 − 2δ + Aδ/2.

Thus t_x+w_x≥11 whenever δ_x≤2. Summing the fixed-i equation gives Σδ_x(t_x+w_x)≤110. With at most one uncovered vertex the left side is at least 11(22−8)=154. There are exactly two uncovered vertices since three would cost 24.

Now Aδ is even. If the odd support of δ is nonempty, fix one odd site y. Each of its fourteen neighbors sees another odd site, and each other odd site covers at most two of those neighbors. This needs at least eight odd sites. Only six units of deficit remain outside the uncovered vertices. Consequently the complete t histogram is

    t=0 twice,     t=6 three times,     t=8 on the other 94 sites.

Let X consist of the three sites with t=6 and let e_X count their internal edges. At either uncovered vertex the equation t+w=0 gives (Aδ)_x=2. Hence it has exactly one neighbor in X. On X the sum of t+w is 33+8+2e_X. The contribution 8 comes from the two edges to uncovered vertices. Each H_i contains one member of X if d_i=0 and none if d_i=1. Thus 55−2d=41+2e_X and

    d = 7−e_X ∈ {4,5,6,7}.

## Pair inequalities valid on the whole rank

Write R=b+3(c+d). Counting intersections on the supports gives

    R = Σ_x binom(t_x,2) − binom(F,2) ≥ 103F−4473.

At F=55 the histogram gives equality, R=1192. At F≤54 use binom(t,2)≥7t−28 and binom(F,2)≤53F/2 to get R≥(143/2)F−2772, sufficient on that interval. Also d≥4(F−54) throughout.

Let P=G127 and C=G444, and write A125 for the genuine positive-charge 125 count and L20,L24 for the unoriented neutral counts. The [Fano endpoint inequalities](../2026-12-21-fano-endpoint-injections/) were stated for ordered pairs. In the unordered convention they give

    a≤A125,    b≤P/2,    c≤min(C/2,U/2),
    c+d≤min(L20,V/2),    a+b≤L24,    3a≤E.

For b use the [actual shared edge](../2026-12-24-fano-k2-common-edge.md), which makes both 127 images unit regardless of N. For the last inequality, distinct product-one pairs give distinct unoriented 026 differences, with exactly three edges per shore as shown in the same endpoint proof.

By the [fourfold injections and independent-family bound](../2026-12-28-fano-pairs-335-337-and-cap-28/), 4d≤Z and b≥F−28. In particular Z≥16(F−54) and P≥2F−56. Each of C/2+Z/4, U/2+Z/4, L20 and V/2 is an upper bound on c+d. Substitute these bounds either into R or into a+b+c+d=binom(F,2)≥54F−1485. These are exactly the added pair inequalities in the checker.

## Reproducing the ten rational certificates

Run `python3 -IB verify.py` in this directory. The [checker](verify.py) uses only Python's standard library, the four price files here and SHA-checked source files in this checkout. It reconstructs the [original 221 coordinates](../2026-12-26-rank38-three-stock-whole-rank/) without adding marker absences. It uses [D≤142](../2026-12-28-rank38-ordinary-016-cap142/) and the [Fano endpoint matching](../2026-12-21-rank38-Fano-337-bounds/) G222≥G014. The [genuine charged counts](../2026-12-27-rank38-fourth-no230-exclusion/) are 344 U228 and 344 U230. Likewise [A125 is 344 U125](../2026-12-26-rank38-fourth-six-remaining-supports/). The neutral count is T=L26−4g and [2E=238392 atom478−12g](../2026-12-28-genuine026-original-edge-stock/).

Each price is a positive rational combination of inequalities and a signed combination of equalities. The checker tests all 221 coefficients, including the constant, before taking an integer ceiling. The edge row first multiplies the rational inequality by four. The [output](replay.txt) lists the two term counts for each price. No solver or approximate comparison is needed.
