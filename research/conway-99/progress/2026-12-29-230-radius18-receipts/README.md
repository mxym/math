# Real and finite rooted moments force 230s at half-distance at most 18

Zhang, Yongxian

At rank 38, at most **614** genuine positive-charge 230s can have one common positive station and all mutual half squared distances at least 19. With the [required 15571/15577 fields](https://github.com/mxym/math/commit/dcced22a75ddbec513a01529be9eb605284da6f0), this forces a field-disjoint matching of **188/191** common-positive pairs of half-distance at most 18 in the no-127 first entrance (without/with 228). Indeed after deleting a maximal such matching, each unmatched field is marked at its four positive stations and the unmatched count is at most floor(99·614/4). This matching is not asserted to be disjoint from the earlier longer-distance matchings.

There is also a quantitatively different alternative. **If there is no common-positive pair at half-distance ≤17**, the graph must carry at least **144879 / 147354** marked receipts (p, unordered pair), with both fields positive at p and distance *exactly* 18. At most four receipts can be from a given pair. More generally after removing the ends of any maximal ≤17 matching the same quadratic bound below applies to the remaining population. Neither the marks nor the pairs are automatically distinct axes. Each actual unoriented nonunit 036 difference axis can furnish at most seven marked receipts in this case, and at most six if its double counts are 2 and 1, or 2 and 2. An actual unit 036 has at most one receipt **per zero station**, thus at most 63 in the whole graph. The two formal supports are not excluded by these inequalities alone.

## The five rigorously checkable rooted price rows

We use the [common-positive projection and all-rank 33 distance cap](https://github.com/mxym/math/commit/cde65769a6582a86fd5432b42aafa117dc41e280) and the [rank-38 corrected Gram quotient](https://github.com/mxym/math/commit/2d570c91f3b53b1432a2ef55995adac0f64a82d0). The latter has square determinant, hence is isometric to dot product on F7^6, as established via the [native discriminant](../2026-12-21-rank38-016-root-budget/README.md). The charge-centered field y=v+(2/9)1 reduces to a norm-one vector and a pair at distance r has finite product 1−r. No division by a root class or assumption that different actual fields give different finite vectors is used.

Look at all 16856 norm-one vectors in this finite space. Index relations 0 through 6 by dot product, except equality (7) and antipodality (8). Witt extension shows that these nine relations exhaust the orbits on ordered pairs: on independent vectors use the linear map between their spans preserving their Gram, including the degenerate Gram cases; the two dependent cases are separated. Let F be the real symmetric relation matrix with entries the following integers divided by 48:
```
                  (0,−1,0,−2,2,0,1,48,−48).
```
For a fixed point and one partner of each type the verifier sums the products over *all* points. It verifies that the square of F is a positive multiple of F. This proves positive semidefiniteness. Pullback with repetitions to actual fields preserves PSD. The real normalized inner product at shared p is x=1−4r/87 in dimension 43; (value on diagonal x=1), and both x and its entrywise product with F are PSD.

Write H_h(b;A,B) for the homogeneous zonal harmonic in dimension 43, on squared lengths A,B and inner product b, normalized to value 1 at three unit arguments. For h=2,3 we use normalized scalar sums (H_h(x;1,1)−c_h)/(1−c_h) with c2=3109/10^7, c3=4372/10^7. Only **nonnegativity of the sum** over an actual family is needed for these corrected scalar rows; there is no entrywise product of a corrected row with another kernel.

Here is the projection debit for any mixture of isolated and non-isolated positive p. The −4 eigenspace projector is P=(3I−A+J/9)/7. Project its columns off the p direction, writing t_i=P e_i−(P_ip/P_pp) P e_p. Let u be the similarly projected y (u²=R=87/4). In the first group of 14 neighbors the squared lengths of t_i are 20/49, and the inner products with one fixed group member have multiplicities 1,1,12 for 20/49,−8/49,−1/49 (the root link is a matching). In the second group of 84 nonneighbors the squared lengths are 87/196; the same-group products have multiplicities 1,12,71 for 87/196,−25/196,3/196. These follow directly from P_ip; for the far group its 14 neighbors include exactly two of the root's neighbors. Let e=0 or 1 count the positive neighbors of p in v (positive edges form a matching). Then u·t_i has these group multisets:
```
near:  e × 11/7,   (8+e) × (−3/7),  (6−2e) × 4/7;
far:  (3−e) × 33/28, (18−e) × (−23/28), (63+2e) × 5/28.
```
For h=2 take the harmonic feature sum S of the near t_i; for h=3 take the far sum. Its squared length G and its pairing b_e with the feature of u are obtained by these displayed lists and the addition theorem. Exact checks give G>0, b_0 b_1>0, |b_1|≥|b_0| and b_0²≥c_h G R^h. Thus even for a mixture, the squared norm of the sum of m normalized features is ≥m²c_h by projection on S; this proves the asserted nonnegative scalar sum.

Form P0 with positive weights (2121330,26983586,374352,119462097,464663336) applied to (F,x,xF,corrected h2,corrected h3). Let s be minus the largest P0 entry over all admissible relations of radii 19..33 (parallel and antiparallel finite images included whenever allowed). Then s>0 and the price 1+P0/s has diagonal K=374459559110669514614324384/609268687125428507383991, strictly between 614 and 615. All its far entries are ≤0. At r=18 the only finite relation is 4; the price value is W=53267882748798970313202305/17059523239511998206751748. On m fields its sum is ≥m². For a family at minimum 19 this proves m≤614. For a global family of V fields at common-positive minimum distance 18, put m_p equal to its root populations and T equal to the number of unordered distance-18 pairs marked by common positive p. Summing over roots (each off-diagonal counted twice) gives
```
           2 W T ≥ Σ_p m_p² − K·4V ≥ (4V)²/99 − 4K V.
```
The right hand side is increasing at and above the two quoted lower bounds for V; do not round the average m_p. The counts in the opening follow by exact rational ceiling.

## Why a single real difference axis cannot receive all the marks

Within this minimum-18 residual family write each realization of an oriented norm-36 δ as w_i=v_i−δ. For two such different realizations the cross half-distances both equal 18+r(v_i,v_j). In particular no shared positive site p of the first pair can be a shared positive of the second: the same-side distance would be ≥18, whereas the cross distance ≤33 since p would remain positive in both cross fields. All shared sites are zeros of δ; a unit 036 has 63 zeros. This does **not** claim one realization per unit axis globally.

For a nonunit δ orient so that its number a of positive doubles is at least its number b of negative doubles. The [complete raw-036 histogram](../2026-12-28-genuine230-disjoint/raw036_hist.md) gives 1≤a≤2, 0≤b≤a. Alternatively a shared positive leaves at most three private positives and twice-positive 036 stations invert to an actual 230, which has the two marked doubles of D_ab−v and no third. As all v_i are positive at a common double, their mutual distances are ≥18. Let k_i≥1 be the number of positive sites common to v_i and w_i, k=Σk_i for m different realizations. Put z_i=(v_i+w_i)/2, z_i²=21. Then ||Σz_i||²≤21m²−18m(m−1). Doubles contribute zero to this sum. There are s+=18−3a−b and s−=18−a−3b single coordinates, and z=63+3(a+b) zero coordinates. In the plus-single class each z_i is ±1/2, with exactly 4−a−k_i positive; in the minus-single class similarly 4−b−k_i. On the zero coordinates the sum of z_i is 2k_i−12−a−b: subtract the two single-class sums from the full coordinate sum −22.

Let C_n(t) be the least sum of squares of n integers of sum t, and L(s,j)=4C_s((4−j)m−k)−4m((4−j)m−k)+s m². Integrality therefore requires
```
 L(s+,a)+L(s−,b)+4C_z(2k−(12+a+b)m) ≤84m²−72m(m−1).
```
The complete five double-count classes are checked for 1≤m≤7 and m≤k≤(4−a)m. None permits seven realizations, so taking a subset excludes larger families. Across every remaining value m, k≤7 and in the two stated classes k≤6. The number k counts all marked common positives for this actual axis, not just one root per pair. In the histogram notation N_ij for signed double-count classes the resulting global receipt supply is at most
```
     63 N00/2 + 7(R−N00)/2 − N21 − N22/2.
```
For the last term use sign symmetry: 2/1 or 1/2 supplies one unoriented axis per signed (2,1), and (2,2) supplies one per two signed fields. This may be an overestimate, not an assumption that all raw axes occur.

Run `python3 -IB verify.py` (standard library only). It recomputes both station projections, all finite Gram products, the 19 far pair relations, and the five integral inverse tariffs.
