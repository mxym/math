# A cubic angular bound for real 022 pairs and signing triples on the last seven-family support

Zhang, Yongxian

Suppose rank 38 and the genuine palette {016,020,121,125,127,226,337}. Let S=0 or 1 count nonliteral native 123s. Partition the unoriented true 022 lines by projective finite residue, and orient each entire class to the same finite vector. Write F for the total number of unordered same-class pairs at real product 8 whose two signed-unit fields have no opposite entry at a common point. This is a stock of actual compatible pairs, **not** the number of single 022s. We prove
```
                     S=0        S=1
actual pair stock F  10,470      6,981   (upper bounds)
signing triples      13,960      9,308   (upper bounds)
```
The second row includes every exchange-25 support, **including supports with only one, two or three actual positive pairs**. It counts those triples of sign-lines contained in a common projective finite residue, not all triples of arbitrary sign-lines. Unrelated finite residues do not receive separate copies of the budget. This is a necessary condition on a seven-type subfamily, not a contradiction for the palette or the whole rank.

## An integer cubic moment with a large negative coefficient on real rectangles

The exact [two-sphere stocks](https://github.com/mxym/math/commit/b48b1e0a62e52e51afec9210b064d633a87d9b57) give (L022,U028) at most (337,466) when S=0 or (227,452) when S=1. U counts only genuine **native** 028s. We use the [parallel-edge proof and nonunit correction](https://github.com/mxym/math/commit/183ed6c693cf9a22ea223be4a5f0aa630addf76f): any m-line class has only three real products −6,1,8; at most h=S floor(3m/2) product-eight pairs fail to be genuine, and each one vertex has at most 3S such neighbors. Denote their three total pair counts by e_r, and denote the usable count in this class by f. Then e8−h≤f≤e8. For t one of the ten unordered multisets of three edge products, let n_t count actual triples of distinct 022s. Every e_r occurs (m−2) times among the triples, with its multiplicity counted in each multiset.

Put T=n_{−6,8,8}. The old parallel-edge proof yields the pair of inequalities
```
T ≥ Σ_α k_α(k_α−1) ≥ 2j f−U j(j+1),     j any nonnegative integer;
T ≤ (20+6S) e_−6 .
```
For the first inequality, fix the orientation of each compatible native difference line α. The k_α parallel edges have high endpoints x_i and low endpoints y_i=x_i−α. For i≠j the high-high and low-low products are 8, the cross ones −6. Fix an order on the actual vertices to choose a first endpoint x for each negative pair {x,y}. For each parallel-edge rectangle charged to this pair via α, take as middle vertex its α-neighbor of x. This gives a triple counted by T. The negative pair, its chosen endpoint and the middle vertex recover the α-line and the rectangle, even if its horizontal side is not genuine. The integer lower tangent is k(k−1)−2jk+j(j+1)=(k−j)(k−j−1)≥0; unused native axes can be inserted with k=0. For the upper bound, any middle vertex compatible with both x and y produces one of at most ten unordered decompositions of x−y into two orthogonal native 028 legs as in the cited proof, with at most two choices of middle point. To see the complementary corner is actual, write the middle point as g and form x+y−g; it has norm 22, is in the same class, and all ordinary square-22 fields are unit on this palette. The no-opposite property is preserved on the complementary sides: at a site where x+ y−g and x would have opposite nonzero signs, x and g or y and g already have opposite signs (or the complementary field would not be unit). Equivalently, the sides are the already genuine differences x−g, y−g, and two unit endpoints with genuine unit difference cannot overlap oppositely. The other middle points use a nongenuine edge at x or y, at most 6S altogether.

The new constraint is not a sample of angle patterns. The neutral fields lie in the 44-dimensional real −4 eigenspace (the other nonconstant eigenvalue is 3 of multiplicity 54, by the SRG equation and trace). Fix a true 022 field a in the class. For every other b, form v_b=√22(b−(a·b)a/22), so that v_b lives in a 43-dimensional real space. Its squared length is 484−r², r=a·b. For c with a·c=s and b·c=t, the product v_b·v_c is 22t−rs. On this space the cubic harmonic kernel
```
K(r,s,t)=45(22t−rs)^3−3(22t−rs)(484−r²)(484−s²)
```
is positive semidefinite, since it equals 45 times the Gram product of the trace-free parts of v_b⊗3 and v_c⊗3. Explicitly the trace-free projection subtracts |v|²/45 times (v_i δ_jk+v_j δ_ik+v_k δ_ij). Use weights +1,0,−1 on the neighbors at products −6,1,8. The weighted quadratic sum is nonnegative separately at every true a. Summing over a, a diagonal b=c contributes twice per unordered pair, and a triple contributes its six permutations, including repeated angle labels. Dividing by the common integer divisor gives the row
```
0 ≤ 458752 e_-6 + 378000 e_8
    −40896 n_--- +1009 n_--1 −280 n_--8
    +2925 n_-18 −120720 n_-88 +2295 n_188 +1440 n_888 ,
```
where a minus sign inside a subscript denotes angle −6. In particular the large negative T coefficient attaches to the same *actual* triples that parallel compatible edges must create. The scalar norm 22m+2Σ_r r e_r≥0 is also available.

## Pure integer replay

For each m=2,…,337 or 227 the attached nonnegative integer row multipliers combine the constraints above, the signed multiplicity equalities, and nonnegativity. The verifier checks the resulting bound on f with the safe bounds e_r,f≤binom(m,2), n_t≤binom(m,3); thus even the explicitly bounded rounding residuals are exact and do not require a numerical solver. The 336+226 receipts are checked, and a dynamic program maximizes the sum of class bounds over **all** partitions of every stock up to the corresponding L022 limit. This gives 10,470 and 6,981. It does not assume one finite class or that separately optimized profiles can coexist.
```
python -I verify.py
```

## All-support reading of the actual 337 budget

For any exchange-25 support U, partition its neutral signing lines by projective finite residue ρ and write s for the number in one such bucket. Orient all its norm-50 signings to the same residue (norm 1 modulo 7); this orientation is possible since the only projective scalars of square 1 are ±1. For distinct w,w′, (w−w′)/2 is integral, native and nonzero. Its norm is positive, a multiple of 14, and at least 28. Its complementary field (w+w′)/2 is nonzero (the lines differ) and has norm at least 14, and the two norms sum to 50. Hence the difference half has norm 28, the sum half is unit 022, and w·w′=−6. In a triple the three sum halves are pairwise compatible product-eight 022s in one class. The [four-completion inverse](https://github.com/mxym/math/commit/d468ea06158fdf5114887f443d4d76ca588ed62d) starts with exactly these properties, independently of how many positive pairs live over U. The three 022s recover the three signings, hence also their support. It follows that
```
3 Σ_(U,ρ) binom(s_(U,ρ),3) ≤ 4F .
```
Neither a pair of signs in different residue classes nor a two-sign bucket is charged as a common-class triple. The signings are ±1 on their common 50 sites. Nine such signings would have 28 binom(9,2)=1008 pairwise disagreements, whereas each site supplies at most floor(9²/4)=20, for only 1000 in total. Thus s≤8.

For the union of contributions from supports with **at most three actual positive pairs** and buckets having s≥k, each bucket contributes at most 6s genuine 337 endpoints and consumes binom(s,3) in the shared budget. The [independently proved three-positive-pair theorem](https://github.com/mxym/math/commit/6d5f825c1da5b9643689e065d5ebbf4705cdaca5) shows this covers **every U** in the palette. The cubic pair bound itself does not depend on that theorem. Counting incidences can only overcount the union of genuine fields. The [lower 337 stocks](https://github.com/mxym/math/commit/b48b1e0a62e52e51afec9210b064d633a87d9b57) then imply the following minima for **distinct fields not obtained** in the indicated class:

| S | s≥4 | s≥5 | s≥6 | s≥7 | s=8 |
|---|---:|---:|---:|---:|---:|
| 0 | 12,566 | 54,446 | 71,198 | 79,604 | 84,374 |
| 1 | 41,120 | 69,068 | 80,228 | 85,832 | 89,000 |

This does not by itself narrow the previously proved total G337 interval. Fields may occur in multiple other buckets, on lower multiplicity supports, or not in this exchange construction.
