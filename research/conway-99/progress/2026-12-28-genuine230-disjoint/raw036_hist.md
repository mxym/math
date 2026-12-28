# Complete real 036 double-coordinate histogram and competition for 016 sources

Zhang, Yongxian

Count each **signed** real charge-zero, norm-36 field Q once; Q and -Q are different. Put p=#(Q=+2), n=#(Q=-2), and N_ij=#(p=i,n=j). Then p,n<=2 and N_ij=N_ji. This statement holds for the entire raw shell. Three coordinate moments have the following complete rank-38 expressions (a_i are the original indexed atoms):
```
R = Σ 1     = 344(4a45+4a47+4a76+2a95+4a138+2a164+a406+2a416+2a424)
M = Σ p     = 34056(a45+a47+a95+a138+a416)
C = Σ p n   = 2860704 a416+476784 a778
P = Σ_j N_2j = 6V−J,        H = Σ_j j N_2j = 4J+Z,    Z=2860704 a2643.
```
V counts **all** charge-positive genuine 230s, including unrooted and singly rooted ones. J counts their positive edges. Z is their zero-centered positive-pair stock from [the physical a2643 proof](isolated_stock.md). For any s=N_22, the other physical histogram cells are uniquely determined:
```
N21=H−2s;                 N20=P−H+s;
N11=C−4H+4s;              N10=M−2P−C+3H−2s;
N00=R−2M+2P+C−2H+s.
```
All are nonnegative integers. In particular this uses actual signed fields, not a separate fit of (potentially incompatible) per-shell populations.

**Normalization.** An extremal coordinate >=3 in absolute value shifts by its station vector toward zero to a charge-one vector (up to sign) of cost at most 17, below the unit-charge floor. For two positive doubles a,b, adjacency would give D_ab−Q of cost 16 and charge 2; nonadjacency gives charge 2, cost 30, genuine 230 w. Conversely every nonadjacent positive pair of an actual w yields one such Q=D_ab−w, whose only positive doubles are the two named sites. The same applies after negation. Thus p,n<=2. Every one of the 25 ordered nonedge marked 036 cells in the allowed alphabet {-2,-1,0,1,2} is physically indexed in the input atlas. Summing the properly normalized 344W−343C entries, summing just the first value +2 times 99, and counting (+2,-2) over 8316 ordered nonedges and 1386 oriented edges gives R,M,C respectively.

For the two-positive-double slice, [the reversible 036 switch](switch036.md) gives exactly n=t+z, the number of matched positive endpoints of a,b plus their common zeros in w. Summing t over all nonadjacent positive pairs of w counts each of its positive edges four times, since each endpoint sees exactly two other positives by nonedges besides its partner. Summing z gives Z. This proves P and H. The histogram inversion is linear and the checker separately tests every symmetric point-mass basis. Also, nonadjacent opposite-sign doubles of Q satisfy the rank-free reversible relation L=d_a−d_b−Q, an oriented signed-unit 022 with L(a)=1,L(b)=-1, and conversely. An oriented 022 with i internal edges in each shore has 121−(44+2i)=77−2i opposite-shore nonedges. Hence the exact mixed nonedge contribution alone equals 2860704 a416 =154L22−2J, using the [positive-edge transfer](two_edge_stock.md).

**Physical source tariffs.** Work now on the no-018/no-026 fourth supports, where shared double roots are impossible. Let b be the number of **unoriented actual 016 pairs of absolute product two**. Orient each pair acutely; the two choices give distinct opposite signed Q=f+g of norm 36. By the underlying [016 Sidon theorem](../2026-12-24-all-016-sidon/) no two such pairs use the same Q. Classify each projective pair by the unordered multiplicities of its positive/negative agreements, equivalently the doubled-site counts of its sum. Denote the four counts by b11,b20,b21,b22. These exhaust b: the total agreements are 2,3 or 4 (at most two in either sign), and may not be below two by the product. Consequently
```
2 b11 <= N11,     b20 <= N20,     b21 <= N21,     2 b22 <= N22.
```
Whenever p=2, Q from one of these source pairs is exactly one actual marked 230 root, and conversely this describes every 016 root by its defining positive-pair inverse. Thus the number of such root flags is r=b20+b21+2b22 <= V+T, where T is the number of disjoint double-root fields. A field with no root is not counted by r. The two collections inside R (the P fields with two positive doubles and the 2b source fields) meet in exactly r, giving
```
5V−J+2b−T <= R,                5V−J+b−T <= M/2.
```
The second follows since the positive-double-one slice M−2P contains at least 2b11 >=2(b−r). Both inequalities count common physical objects only once. This is not an assertion that r attains its upper bound, or an exclusion of either support.

Reproduce the original R,M,C coefficients and the inversion on every histogram basis with `python3 -IB raw036_hist_check.py [path/to/replay.tar.gz]`.
