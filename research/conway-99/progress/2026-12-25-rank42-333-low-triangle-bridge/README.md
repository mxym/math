# The 343 split price and an actual 6-to-16 switch for every low 333 triangle

Zhang, Yongxian

Work on the [selected determinant-49 rank-42 three-type face](https://github.com/mxym/math/commit/81df9236fd992ac2fcceac867f91ac3cab0d3abd). The intersection spectrum and the signed residues of actual equitable 33-sets are as there. The following bounds apply whether or not a signed sector has any middle (intersection-12) edges. Neither is an exclusion of the whole face.

1. For any two marks meeting at five vertices, their common five induce at most **two edges**. The sum of their indicators admits at most **12 unordered actual splittings** into two marks. Each such pair therefore has at most **22 common intersection-19 neighbours**, exactly twice the number of alternative splittings.
2. For every triangle of marks pairwise meeting in five vertices, there is a canonical bijection from the marks simultaneously meeting them in **6,6,6** vertices to those simultaneously meeting them in **16,16,16**. Both counts are at most 7 (and satisfy the finer physical exchange tariff below). The bijection also identifies the individual source and target signed sectors, not just global totals.

## Actual five-point core and 43-station inverse

Let K,O,B be the doubly, never and singly covered vertices of a fixed pair, with sizes 5,38,56. For x write d=d_K(x), e=e(K), and w the number of unordered wedges internal to K (sum of binomial internal degrees). The field g=1_K−1_O=1_U+1_V−1 satisfies Ag=−4g−6·1. Thus d_O=d+10 on K, d_O=d+2 on O, and d_O=d+6 on B. This gives Σ_O d=50+2e, Σ_B d=20−4e; on B one has d≤2 because x belongs to one of the two equitable marks. Let δ count B-vertices with d=2. The sum of binom(d,2) over all vertices is 2 binom(5,2)−e by the strongly regular common-neighbour numbers. Since binom(d,2)≥d−1 on O,
```
w+δ ≤ 8−3e;   hence e≤2 and 0≤δ≤8−3e.
```
Put Y=K∪O. It induces m=113+4e edges, and its degree-square sum is **exactly** D=1412+104e−8δ. Indeed the Y-degrees on K and O are 10+2d and 2+2d respectively; Σ_K d²=2e+2w, Σ_O d²=50+2e+2(20−e−w−δ). For x in B the Y-degree is 6+2d. Its 14 neighbours form seven disjoint pairs. At least max(0,2d−1) of those pairs are wholly in Y. Summation on B gives at least (20−4e)+δ distinct edges of Y capped externally: the cap is unique since λ=1. Thus the number of actual internal triangles of Y satisfies
```
t ≤ floor((m−20+4e−δ)/3).
```

The full matrix W=27I−9A+J is 63 times the rank-44 orthogonal projector onto the −4 eigenspace (by the strongly regular identity). Its 43-site principal block has eigenvalues in [0,63]. Writing k=43, its first two traces and a lower bound for the third are
```
R1=28k,   R2=27²k+54k+k²+126m,
R3≥k·27³+3·27²k+81(k²+126m)+k³−27k·2m+243D−4374 t_max .
```
The expansion uses tr(A_Y³)=6t and the actual degree-square sum. For x∈[0,63], 1−(1−x/a)²(1−x/63) is zero at zero and at most one for any a>0. With B0=2(R1−R2/63), C0=R2−R3_lower/63, choose positive a=2C0/B0. Thus rank ≥R1/63+B0²/(4C0). All three e and all possible δ give rank>31. The smallest strict bound is 13024164/420115 at e=2,δ=1 (31.0014…, so exact arithmetic matters).

All unordered splittings of this sum have the same signed sector: every pair at overlap five has a common signed label c, and 2c fixes c in characteristic seven. Between two different splittings all four cross-intersections are 19: each member's two cross centred products must sum to 16 and both are at most 8 in this sector. Thus the respective pair-difference vectors, oriented arbitrarily, are nonzero, mutually orthogonal and supported on B. They are −4 eigenvectors, orthogonal to all the station projections on Y. At most 44−32=12 can exist. Equivalently, fixing a low pair U,V, any common high neighbour X uniquely produces the other mark via r_U+r_V−r_X (square 22, affine integral charge-three representative); all alternative split vertices are common high neighbours. This proves statement 1. In particular the count of unordered low-opposite high wedges is exactly 4·Σ_y binom(h_y,2), where h_y≤12 is the number of splittings of each actual intersection-five sum, and is at most 22J5.

## The exact full-family 030 bridge

For A,B,C pairwise of overlap five take r_T=1/3−1_T and q=r_A+r_B+r_C. The [unit 030 proof](https://github.com/mxym/math/commit/72cc8f1a0435d1e74e575d046388236b1e418611) gives disjoint positive and negative shores Q,P of fifteen vertices each; on the other 69 vertices exactly one parent occurs. P is the disjoint union of the three pair intersections of size five; Q is outside all three. The three singleton groups each have 23 vertices.

If W has contacts (6,6,6) then q·r_W=−15, hence W contains all Q and none of P. Its remaining 18 vertices occur six in each singleton group. The native field r_W+q has norm squared 22 and raw representative −1_W+q, i.e. the mark W' obtained by replacing Q by P and retaining those 18 vertices. It has contacts (16,16,16). Conversely a (16,16,16) mark contains all P and none of Q, with the same six-per-group requirement, and subtracting q recovers W. The source label d goes to d+3c, for c the triangle sector. Enumerating the possible intersection residues shows these are **all** 333 exchanges of this oriented q: for another mark its three intersection numbers are congruent modulo seven and lie in the same allowed row; the only possible sums 18 and 48 occur in the two indicated constant triples. For one of the three parents itself q·r=10, not an exchange. Summing these bijections over triangles is valid with multiplicity; it does not assert a unique triangle for each unit030.

For completeness, every neutral unit030 (whether or not arising from such a triangle) has e=e(P)=e(Q)≤7. For z outside P∪Q let d_z count its P-neighbours (equally Q-neighbours); let w_P,w_Q be the wedge counts of the internal shore graphs. At a Q-point its P-degree is four plus its Q-degree; Σ_z d_z=150−4e. Counting all common neighbours of unordered pairs in P gives
```
5e+w_P+w_Q+Σ_z (d_z−1)(d_z−2)/2 = 39 .
```
The summands are nonnegative even when d_z=0. From the [actual halfweight-15 exchange bound](../2026-12-24-rank42-333-disjoint-switches), at e=0,1,…,7 the common number of 6-triples and 16-triples for this chosen triangle is at most 7,4,4,3,1,1,1,0. These are counts of true sets, not of possible residues.

Run `python3 -I -B verify.py` here. The Python standard-library checker tests every e/δ combination with rational arithmetic and all eight possible signed sector rows.
