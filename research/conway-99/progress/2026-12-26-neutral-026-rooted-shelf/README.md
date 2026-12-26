# A charge-one inventory for duplicate neutral slots: 98,344 rooted and 19,669 distinct fields without 018 and 337

Zhang, Yongxian

In a hypothetical rank-38 Conway graph with neither a genuine 018 nor a 337, there must be at least **98,344 distinct rooted integral charge-one fields** of the form below, belonging to **at least 19,669 distinct fields** of odd squared norm between 45 and 85. Roots of each field are independent, and at most five can issue it. This is a necessary condition, not a contradiction or an upper bound on the size of the shell. With only 018 excluded, the original four-family surplus satisfies **R−B ≥ 28,437**, improving the previous [24,671](../2026-12-24-repriced-016-global-24671-47949-34330.md). The restrictions defining the two statements are different.

## Global input: actual four-family records

Let D,N,T count unoriented true signed-unit 016,018,026, respectively, and B count true positive-charge 337. The inherited four-family account gives R−B ≥ 16D+18N+2T+B−55,440: R is total records less the number of distinct occupied slots. There are 99 times 560 available slots (p,Q), with Q an independent four-subset of the fourteen neighbors of p, using four different matching edges. This is the original account, not an excess over two and not a sum of unordered pair counts.

The accompanying certificates combine nonnegative inequalities and signed equalities on all 221 original coordinates, with no auxiliary bins. N=0 annihilates every 018 pair, every mixed 018/016 pair, and every triple of 018 lines. The NB file adds only B=0. In particular G121 is not assumed zero: T=G026/2−4G121, not the raw 026 shell. The base is the pinned [three-stock verifier](https://github.com/mxym/math/commit/20124dd72fdec10b14e756ca84b4747938fd1cce); the mixed-024 split and angle-six removal are the whole-graph results [here](https://github.com/mxym/math/commit/fdfe30a85882f4523e520a0872d57d1c3a3dd17e) and [here](https://github.com/mxym/math/commit/8e5c77ac438d7e63e1415fdaba262452f091ddf0). For the objective 16D+18N+2T+B−55,440 the exact intercepts are 158877650567/5587053 (N) and 163024605331/1657716 (NB). The latter objective is even on NB; the integer bounds are 28,437 and 98,344 respectively.

## Recovering the excess as distinct rooted tickets on NB

Arrange each occupied neutral slot once and for all with a founder f, choosing a true 016 first if available, otherwise 018 first, otherwise 026; break ties with any fixed order. Orient at the root p positively. For each further true 026 record g in the slot record
 W = d_p − f − g,   d_p=(3I−A)e_p.
On NB **these are exactly all the excess records**: there are no 337 or 018 records and two 016s cannot occupy one slot (the original 016 four-neighbor uniqueness). Hence each of the R extra records has one such ticket. More generally the construction works for the actual 026 extras at any ranks and palettes, not for arbitrary 337 or 018 extras. Its normalization is AW=−4W−2, ΣW=−11. Since f and g both take 1 at p, −1 on Q, and 0 at its other ten neighbors, W takes 1 at p and on Q, and −1 on the other ten. Given (W,p), its positive neighbors are exactly Q, which determines f, and g=d_p−f−W. No collision is possible for the ordered pair (W,p).

## The real cost, and the far-site obstruction

Distinct sign-oriented fields in this slot have r=||f−g||²/2≥7 (neutral minimum 14). By d_p²=23, d_p·f=d_p·g=7, the exact squared norm is 2(||f||²+||g||²)−5−2r, so at most 85. For the lower bound, in fact allow Q to use k complete matched pairs inside N(p), k=0,1,2 (k=0 in the physical slot). The other 84 vertices biject with all pairs of nonmated vertices in N(p) via their two parents. The eigen-equation at each vertex in Q shows that the sum of far values counted over its four parents in Q is −24−4k: each such parent contributes −6 or −8 according as its mate is outside or inside Q. Over the other ten parents the far-value sum is 12+4k (0 if the mate is in Q, 2 otherwise). Give a parent in Q weight −3/2 and any other parent +1/2. For an integer z at the far vertex with parents i,j, one has
 z² ≥ (λ_i+λ_j)z − 2[ both i,j in Q ],
since the coefficients are −3,−1,+1. There are exactly 6−k nonmated Q-pairs. The fifteen near-and-root squares sum to 15, so the lower bound is 15 + (−3/2)(−24−4k)+(12+4k)/2 − 2(6−k) = 45+10k. In particular two 026s in a physical slot have r≤27; with k=1,2 the analogous radius is ≤22,17.

## Independent roots, signed mass and the bound five

Assume there is no 337. If adjacent p,q were two issuing roots for the same W, W(q)=1 implies q∈Q for the decomposition at p. The triangle mate x of pq is outside Q because Q is independent. In N(q), p belongs to both f,g supports; x belongs to neither. None of the other twelve sites is adjacent to p, and W takes only ±1 there (q issues a ticket). At each, exactly one of f,g is nonzero since W=−f−g there. The total support incidence in N(q) for f and g is thus 14. But each source takes −1 at q; if its own-shore degree is j then its total support incidence there is 4+2j. Thus the two own-shore degrees sum to 3. The 016 and 018 shores are independent; for true 026 each degree is at most 2 and any degree two yields a true 337 by the [026 path transfer](../2026-12-20-unit-26-37-transport.md). Without 337, the sum is at most 2. Thus all issuing roots of a fixed W are pairwise nonadjacent.

Suppose the founder has m=8,9 or 13 points of either sign. Write s for the total positive mass of W and c for the number of sites of opposite signed overlap of f and g. The five positive near/root units contribute 5; away from the closed neighborhood W=−f−g, with negative input masses m−4 and 13−4 and one cancellation per opposite overlap. Hence s=m+10−c≤23 and the negative mass is s+11. Every station value has magnitude at most two. If W issues t tickets, each issuing root has four positive unit neighbors and ten negative unit neighbors. Positive unit sites outside the independent roots therefore receive 4t incidences; negative unit sites receive 10t. For v incidences over h boxes let β(v,h) be the minimum sum of binomial(occupancy,2), attained by the balanced integer distribution (infeasible if h=0 and v>0). Any two roots have exactly two common neighbors. Thus
 β(4t,s−t) + β(10t,s+11) ≤ t(t−1).
For s≤18,19,23 the integer maxima of t are 3,4,5 respectively. If a and b are the numbers of positive and negative double sites, one can replace the respective available site counts by s−2a−t and s+11−2b. For t=5 the only possible (s,a,b,||W||²) are (22,0,0,55), (23,0,0,57), (23,1,0,59), (23,0,1,59): here ||W||²=11+2s+2a+2b. All other fields issue at most four tickets. This proves the stated count of distinct fields by ceiling(98,344/5); the four narrow cases are necessary types, not examples of a graph.

## Reproduce

Run the pure Python integer shell checks with `python3 -IB verify.py`. For the two exact prices add the unchanged published source archive, atlas-generating base script, and three-stock check.py:
```
python3 -IB verify.py source.zip base.py /path/to/three-stock/check.py
```
Inputs are digest-checked, and both certificates are checked coefficient by coefficient. Expected nonzero rows 85/88, positive inequality rows 68/65; no floating-point solver is used.

Independent cold replay reproduced both original-coordinate certificates: N, 85 priced rows/68 positive, exact 158877650567/5587053 and integer lower 28437; NB, 88 priced rows/65 positive, exact 163024605331/1657716 and even integer lower 98344. The standard-library rooted-ticket and signed-mass checks also passed. This requires a large actual inventory; no upper-stock contradiction is claimed.
