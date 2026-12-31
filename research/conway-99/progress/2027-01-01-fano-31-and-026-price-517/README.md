# At 31 Fano axes there are at most 46 four-contacts; a uniform 026 count

Zhang, Yongxian

In a hypothetical Conway graph of station rank 38, denote the true unoriented 018 and 026 populations by N and T. Then

    T + 13N ≥ 504,       and       N=0 implies T≥517.

These are necessary counts and not exclusions of the corresponding branches. The improvement uses a separate upper bound for **31** axes. It is not enough just to improve the case of 32.

## The 31-axis layer

Use the [selected-family intersection identities](../2027-01-01-f32-at-least-eight/) and the [single-edge counts](../2027-01-01-fano-four-single-edge-34/). Suppose there are 31 genuine Fano axes. Call a pair strong when its absolute product is four, blue when two. Let h be the number of strong pairs. At each station write k for support occupancy, w for blind occupancy, δ=5−k. Let (a,b,c,d,z) count positive deficits 1 through 5, and D=Σδ². Use A for physical adjacency.

We have Σδ=61, Aδ=2(w+δ−1), and each axis of strong degree r has deficit 11−2r on its support and blind set together. Thus

    Σδ(k+w)=341−4h,      Σδw=D+36−4h,
    δᵀAδ=4D−50−8h.

The blue-degree sum is 501+D−6h. Each blue pair shares one physical edge and each strong pair four, and no edge belongs to three axes. Hence the number E of physical edges on exactly one axis is

    E = 28·31 − (501+D−6h) − 8h = 367−D−2h.

The [five-axis two-single theorem](../2027-01-01-fano-two-single-tips-at-most-one/) depends only on the local occupancy. Its strong-pair accounting therefore applies with this E:

    L=E−99−c−d+z ≥ 0,        4h ≤ 99+2a+b−d−z+3L.

Explicitly the single-degree lower bounds for k=1 through 5 are 4,4,2,2,2. Every exception consumes at least one unit of L. Through k=1,2,3,4 stations there are at most 0,1,2,3 strong pairs. At k=5 there is at most one unless the single degree exceeds two, in which case there are at most four. Each strong pair is counted at four stations.

The integral vector t=(A+4I)δ/2 has sum 549. Since (A+4I)²=7(A+4I)+2J where J denotes the all-ones matrix, its squared length is 14(D−h)+1773. Put v=t−5·1=w+3δ−6. Then

    14(D−h)−1296 = Σv(v−1) ≥ 6c+30d+72z.

Here each summand is nonnegative and at deficits 3,4,5 we have v≥3,6,9 respectively. Finally the odd deficit set O has odd size and every degree into it is even. From A²=12I−A+2J, the sum of d_O(x)(d_O(x)−2) over vertices x is 2(|O|(|O|−8)−e(O)), where e(O) counts internal edges. Every summand is a nonnegative multiple of eight. Consequently |O|≥9, and the expression inside parentheses is nonnegative and divisible by four. Since 11−2r is odd, Σ_O(k+w)≥31.

Enumerate a+2b+3c+4d+5z=61. Use the two L inequalities, nonnegative Σδw, the v inequality, and |O|≥9. There is no surviving list for h=48; all these tests only become stronger as h increases. For h=47 there remain 40 populations and 394 nonnegative blind-total lists W_i=Σ_{δ=i} w with W_i≤31n_i, ΣiW_i=D+36−4h, and the stated odd-set coverage bound. Here n_i is the size of positive class i.

Use the [deficit-table method](../2027-01-01-fano-two-single-tips-34-table/) but with the weighted row totals for 31 axes: a symmetric table H of directed edge counts between positive classes must have even diagonal and Σ_j jH_ij=2((i−1)n_i+W_i). For each class i include H_0i=14n_i−Σ_{j>0}H_ji as the incoming count from the zero class. The common-neighbor sum for pairs in class i is 2 binom(n_i,2)−H_ii/2. Lower-bound the contribution from each receiving class by distributing its degrees into class i as evenly as possible. Apply the simple-graph bounds and the divisibility and sign test on e(O). Just six tables survive. Each row must decompose into n_i nonnegative individual vectors of total degree at most 14, with no self-edges, available class capacities, and even weighted degree at least 2(i−1). None of the six passes. Thus h≤46.

## Uniform price

Now let F vary. The [transfer price](../2027-01-01-ordinary-twelfth-transfer-516/) is

    2399T + 30223N ≥ C + 292(binom(F,2)−h) − 18600F,

with C=1699435 for N=0 and 1665582 otherwise. We have [F≤32](../2027-01-01-fano-at-most-thirtytwo/). For F≤30 use [h≤floor(5F/2)](../2027-01-01-fano-coedge-square-pair/); for F=31 use h≤46 above; and for F=32 use [h≤32](../2027-01-01-fano-two-single-tips-at-most-one/). The resulting lower bounds for the variable term are −452880, −454252 and −459712 respectively. Consequently

    N=0:   2399T ≥ 1239723 > 2399·516,
    N≥1:   2399(T+13N) ≥ 1665582−459712+964N ≥ 1206834 > 2399·503.

## Near equality forces the top Fano layer

Restricting to F≤31 improves the variable term to at least −454252. This forces T≥520 without 018 and T+13N≥506 generally. Thus **all** the cases below require F=32. Inserting this into the price gives the following additional necessary conditions:

* At N=0 and T=517, 518 or 519 the respective lower bounds on h are 31, 22 or 14. In particular T=517 leaves only h=31 or 32.
* If T+13N=504, then N is 1, 2 or 3 and h is at least 25, 28 or 31 respectively.
* If T+13N=505, then N is 1 through 5 and the respective lower bounds are 17, 20, 23, 26 and 30.

These are implications, not witnesses for the endpoint counts. For example in the first bullet h must be at least the ceiling of (1249067−2399T)/292. In the other bullets use (1215214+964N−2399(T+13N))/292 instead.

Run `python3 -IBu verify.py` with Python 3.10+ for the integer population tests, all weighted class tables and individual rows, and the final price calculation. No stored tables, external solvers, or numerical feasibility decisions enter the computation.

