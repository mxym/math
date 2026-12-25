# A global joint price for actual 11-by-11 exchange rectangles

Zhang, Yongxian

A pure full-rank identity first restricts *every* pair of actual disjoint genuine 022 directions, irrespective of any 337 source. In the rank-38 seven-family face {016,020,121,125,127,226,337}, the identity also reduces the 55-root-pair bound for any width-22 moving support to 52 (49 if there is no genuine Fano disjoint from the support). We combine these physical constraints **across all** fields and positive pairs to bound R, the total number of genuine same-positive 337 rectangles with both half-widths eleven.

**Counting convention.** Every unordered pair of disjoint actual 022 lines f,g determines a unique U, the union of their supports. Its weight w(f,g) is the number of interchangeable positive-root pairs on that U for the two signing lines f+g and f−g. At a true width-22 midpoint all unit signings on U work; two signing lines determine their unordered pair of complementary axes uniquely. If there are three signings this uses three *different* pairs. Thus R is the sum of these weights over the unoriented physical axes, not a count of all pairs of 337s or all 022 directions. See the [cross-root payment](https://github.com/mxym/math/commit/f7f5f73090df385021ce0e126c259897dbdd8094), [disjoint graph bound](https://github.com/mxym/math/commit/1cbf85ae7c1bbea209adcad4bd7857bf4918b941), and [true 022 ceilings in the two native-123 strata](https://github.com/mxym/math/commit/dd2f7c89dab0fddf2b9e5c728959e7a7b).

## A rank-free axis-pair height identity

Write A for adjacency, D=3I−A, so D²=7D+2J. For a genuine 022 write x for its physical support indicator. Each of its two 11-vertex shores spans the same number m of edges: at any signed site its opposite-shore degree is four plus its own-shore degree d. Thus its support has 44+4m edges. Exterior sites have equal numbers of neighbors on each shore, called height h. In a disjoint pair f,g with respective parameters m,n, all four between-axis shore pairs have the same edge count e, by summing the equal heights first over one shore and then over the other. Put a=e−m−n and j=e+m+n. On each of the 44 support sites let d be its own-shore degree and h the *other* field's height.

The vector D(x_f−x_g)/2 has squared norm 14a−77: the supports are disjoint, its input has zero mass, and the two internal edge counts and four between-shore counts evaluate the quadratic form above. Up to sign its U coordinates are h−d−1/2; off U they are the differences of the two heights. Therefore
```
sum_out (h_f−h_g)^2 + sum_U (h−d)(h−d−1) = 14a−88.
```
Every summand is nonnegative, hence **e≥m+n+7**. No root pair or absence of another shell was used here.

At a support site the degree within U is 4+2r, r=d+h. Summing gives Σr=4j. On the other 55 sites put k=h_f+h_g, half of the U-degree. The first two adjacency moments, from A²=12I−A+2J, give
```
S=Σk=220−4j,        Q=Σk²=880−18j−Σr².
```
In particular j≤55; the 44 integer square-cost minimum for Σr=4j and S²≤55Q exclude every j≥22. Thus any actual disjoint pair has 7≤j≤21, not just those entering a rectangle. Also m≤2 for any genuine 022: if H is its own exterior height, summing same-shore two-walks gives Σ(H−1)(H−2)/2=11−5m−Σ binom(d,2) on its 77 exterior sites (d on the 22 support sites); see the [full derivation](https://github.com/mxym/math/commit/ddb7e579d33024228c41ea74824423e3920c3821).

## The same Fano points pay at many pairs

For a usable U reuse the cross-root theorem cited above: if n_k counts exterior sites at height k and z counts height-three sites on the unique genuine Fano when it exists and misses all of U (zero otherwise), then 2w≤n1+n2+n3+2n4+z. Define p(k) by the coefficients in this row, zero otherwise. The pointwise bounds
```
p(k) ≤ (k+2)/3 − (2/3)[k=3],
p(k) ≤ 4/3−k/2+k²/6 − (1/3)[k=3]
```
on k=0,...,7 give 6w≤330−4j+z and 12w≤660−6j−Σr²+4z (z≤n3). Using r²≥r and r²≥3r−2 yields the usable rows
```
6w ≤ 330−4j+z,     12w ≤ 660−10j+4z,     12w ≤ 748−18j+4z.
```
The exact 44-site square minimum gives w≤49 if z=0 and w≤52 generally; do not use 49 merely because some Fano point has the wrong height. The [one-real-Fano theorem](https://github.com/mxym/math/commit/a00dc81a96d0fcedc78604fb3ce306c58bd49415) applies on this palette.

At a single actual Fano site v, a pair on which it can contribute requires both supports disjoint from that Fano and h_i(v)+h_j(v)=3. Its paid pairs therefore lie across the odd/even bipartition of the **same** axes, not fourteen exceptions chosen independently at every pair. For nonnegative masses x_i on a disjoint clique and F the set of its Fano-avoiding axes this proves
```
Z=Σ_(i<j) x_i x_j z_ij ≤ 14 max_(T⊆F) (Σ_T x_i)(Σ_(F\T) x_i).
```
A four-clique cannot avoid the Fano on all four axes: its complement has only eleven sites.

## How much must an entire clique pay?

Three disjoint 022s have a 33-point complement C, with e_C=4(Σm_i+Σe_ij)−99 by subtracting degree sums from all 693 graph edges. For u=(A+4I)1_C−6·1 the graph equation gives ||u||²=7(2e_C−66). Consequently Σj_ij≥33+Σm_i. If all three supports miss a Fano, then e_C≥45. Indeed two points on the same Fano shore already have two common neighbors inside the opposite shore: the 7·binom(4,2)=42 incidences exhaust all 2·binom(7,2). Hence each exterior point sees either zero Fano sites or one on each shore. There are 70 points of the latter kind and only 15 blind points. At least four of the 19 other sites of C see the Fano. On its fourteen Fano sites, u=d_C−2 has sum at least 36, so its square sum is at least 96. On all of C its sum is 2e_C−66, and it has total mass zero. For e_C=33,37,41 these 14 sites, the remaining 19 of C, and the 66 exterior sites together have minimum squared sum strictly exceeding 7(2e_C−66). Since e_C≡1 mod4 this proves the claim and **Σj_ij≥36+Σm_i** for the Fano-avoiding triangle.

For four disjoint axes the 11-point complement has even degree to itself at every graph site: the four support indicators are even-neighbor sets, as is the whole graph. Writing d_C(x)=2h_x and using its two-walk count gives Σ binom(h_x,2)=(33−e_C)/4. In particular e_C≡1 mod4; e_C≥5 since an even-degree induced graph cannot have a single edge. If e_C≥17 its eleven internal heights have sum e_C≥17, already costing at least six, above the total budget ≤4. Hence e_C=5,9 or 13. Subtracting degrees gives e_C=4(Σm_i+Σe_ij)−363. Therefore **Σ_six j_ij≥92+2Σm_i**. Also every three-axis subclique here has as its complement the fourth axis and those same eleven points. Its complement spans at least 44+5=49 edges, so every such three-face has Σj_ij≥37, even when not all three axes avoid a Fano.

Finally weighted cliques enjoy the real spectral row. Put y=Σx_i 1_(support i), N=Σx_i and s=Σx_i². Its mass is 22N and squared norm is 22s. The least eigenvalue −4 gives y^t A y≥88N²−88s. Expanding its actual internal and crossing edges yields
```
J=Σ_(i<j) x_i x_j j_ij ≥ 11N²−22s + Σ_i m_i x_i(N−2x_i).
```
Using only 0≤m_i≤2 in this term is safe. The unweighted three-/four-clique bounds above strengthen this weighted row when some vertex masses are small.

## From real weighted graphs to a four-bin integer check

Normalize physical axis weights to a probability vector. On any two nonadjacent vertices, the quadratic objective Σ w_ij p_i p_j is affine when their total mass is fixed. Move the whole mass to the better endpoint, without lowering the objective, and repeat until the positive masses make a clique. In this argument nonadjacency means zero *true* weight; any resulting positive clique uses disjoint 22-site supports and hence has size at most four. The procedure also covers zero-weight pairs of disjoint axes. Taking the original probability uniform on the L physical axes puts R/L² below this clique maximum.

Choose N=144 independent draws from the clique probability p. Their counts X_i are nonnegative integers of total N and satisfy E[X_i X_j]=N(N−1)p_i p_j at distinct i,j. The verifier enumerates the at most four *unordered* positive counts. For each eligible Fano-avoidance mask it takes the weighted sums of the three two-root rows above and the pointwise 49/52 price. It lower-bounds J by the spectral row, the clique's total j requirement, and each applicable triangle's total requirement, using only 7≤j≤21: allocate the required excess j to the least expensive pair products first. These are all lower bounds on the *same* J, so they are maximized rather than added. The parity bipartition above bounds Z. All expressions have integral coefficients after scaling by 12. This is a rigorous Bernstein-type upper bound on an exact real quadratic, not a grid approximation to p or an assumption that optimizing populations are real graphs. The executable enumerates all masks up to relaxing additional Fano intersections: with four axes both two- and three-avoiding classes are tried separately, so a triangle is never charged for a Fano it need not contain.

The resulting numerical bounds, including the separate possible-Fano and no-Fano prices, are tabulated below. These upper bounds constrain real width-22 rectangles, **not the number of short pairs N_short of any radius**. The [true all-short lower bounds](https://github.com/mxym/math/commit/7d888dce551ff207a700e282b1e69178c2f18013) are 23,053 / 23,715 and do not by themselves require any member to lie on a rectangle of this one type. No contradiction or candidate graph is asserted.

Run `python3 -I -B verify.py`. No dependencies.

|Count|No genuine Fano in the graph|Allow one genuine Fano|
|--|--:|--:|
|R/L²|≤200/13|≤1018385/61776|
|R with S=0 (L≤334)|≤1,716,246|≤1,839,014|
|R with S=1 (L≤223)|≤765,061|≤819,788|

The single-support 55 bound times all possible 022 pairs would have given 3,058,605 / 1,361,415 before these disjointness and simultaneous-pricing constraints.
