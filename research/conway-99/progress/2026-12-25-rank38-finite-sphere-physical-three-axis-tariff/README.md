# A real three-axis root budget and an integer 336-point Gram certificate

Zhang, Yongxian

On the rank-38 seven-family face {016,020,121,125,127,226,337}, let R count actual same-positive 337 rectangles of half-widths 11 and 11, not the individual short source pairs. If L is the number of genuine unoriented 022s, then
* R ≤ (51/4)L², hence at most 1,422,339 or 634,044 for original nonliteral 123 count S=0 or 1;
* if no genuine Fano exists, R ≤ (961/80)L², hence 1,340,066 or 597,369.

This improves both the [previous all-Fano and Fano-free caps](https://github.com/mxym/math/commit/39fe51cb8082c1582708c6f144a4ceb8b39f318a). The inequalities compare actual sources on different physical supports; they are not a contradiction with the single-short-source lower bound.

## Eligible partners cannot be used twice

Use the [width-22 physical root graph](https://github.com/mxym/math/commit/f7f5f73090df385021ce0e126c259897dbdd8094) for one pair of disjoint 022 axes with union U. Every edge is a real positive pair; its weight w is the number of such edges. An eligible vertex has height k=|N(x)∩U|/2 in {1,2,3,4}. Every edge has endpoint heights totaling at least five and the graph has maximum degree two. The actual partners of a degree-two vertex each have k at least three (and height three requires a disjoint Fano). Let n_i count all exterior sites of height i.

Each edge with a low endpoint (k≤2) has one high endpoint (k=3 or 4), and this high endpoint must have degree one. Thus these edges consume distinct high vertices. Delete the consumed vertices and low vertices. The remaining edges have both ends among the remaining highs and there are at most as many as these highs. Hence w≤n3+n4. The earlier root-graph bound is 2w≤n1+n2+n3+2n4+z, where z counts height-three sites requiring the actual disjoint-Fano exception. Adding twice our bound yields 4w≤n1+n2+3n3+4n4+z≤Σ k+z=220−4j+z. Thus w≤55−j+floor(z/4) without any comparison with another axis.

## How three disjoint physical axes share their root budgets

For three genuine disjoint 022s, let m_i be the number of edges on either signed shore of i and let j_ij be the [actual pair density](https://github.com/mxym/math/commit/3cce5bc07856ad306f1842e86f9e1b173198e005). Write C for the complement of the three supports (33 sites). Put t=Σj−Σm−33, so C spans 33+4t edges. The cited real spectral identity gives for u=((A+4I)1_C−6·1)/2:
~~~
sum u=0,   sum u²=14t.
~~~
All u are integers: each axis has even neighbor count at every site (inside 4+2d, outside 2h); the whole graph has degree fourteen, so C does too modulo two. Thus the total negative mass is at most (Σ|u|)/2 ≤7t.

For a pair U of two supports, the 55 exterior sites comprise C plus the third support. At a site x on that third support its own internal degree is 4+2d for d≥0, whence k_U=(14−d_C(x)−4−2d)/2=2−d−u_x. Any such site of height at least three has u_x≤−1. The 33 sites of C contribute at most 33 to n3+n4; all further eligible partners must pay one negative unit of u on the particular third support. The three third supports are disjoint, proving the **simultaneous positive-part budget**
~~~
Σ_pairs max(w_ij−33,0) ≤ 7t ≤ 7(Σj−33).
~~~
In particular all three weights are ≤33 when their j total is 33. This is not three independent allowances of 7t. It applies to an actual three-clique without requiring a disjoint Fano.

## Exact sphere-price of a real midpoint

The remaining hinge is the previously expensive j=12 pair. For fixed U every midpoint M=y−1_U/2 uses a 55-vector y of two +1s, thirteen −1s. The [common sphere and wedge theorem](https://github.com/mxym/math/commit/39fe51cb8082c1582708c6f144a4ceb8b39f318a) bounds the sum of squared distances of any n chosen distinct physical y by n²R_j. At j=12,13 the respective R_j are 2372/241 and 16130/1783. In particular the squared diameter is less than 42. Build the graph of actual distance-square 16. Among pairs of square <26 there is at most one common neighbor; among the rest, at most three. The count of actual distance-square 14 (parallel Fano) pairs is at most 4 or 3, respectively (zero when no disjoint Fano exists).

As in the [finite four-space derivation](https://github.com/mxym/math/commit/dfbc3318d133cea50b5caca6d262f95de90ae206), choose one common native station x∈U. The residues of T=2M−6d_x lie on the four-square sphere V of norm 4 over the field of seven elements. For squared distance D, their product is 4−2D modulo seven. Repeated residues are allowed. Their original neutral difference is native (multiplying by two is a unit modulo seven), hence has square at least 28. If d midpoints have identical residue, 28 binom(d,2)≤d²R_j implies d≤floor(14/(14−R_j)): 3 or 2 respectively.

For unordered pairs of the chosen midpoints let t_i (i=0,...,6) count those of finite product i except actual equality of residues and antipodality, counted instead as t7 and t8. No nonzero vector of V is its own negative. Let K be the symmetric matrix on V with entries taken from the following row by the same class labels; define W likewise:
~~~
K=(0,10,0,7,−7,0,−10,42,−42)
W=(0,140,0,99,−99,0,−140,594,−594).
~~~
On the 336 actual finite points, K²=28W. The verifier checks each of the 336 entries in the entire row of a fixed point by summing over all 336 intermediate points. All rows follow by orthogonal transitivity: the sum or difference of two norm-four vectors has nonzero norm, and a reflection in it followed by negation when necessary carries one to the other, preserving all nine class labels. Thus W is positive semidefinite, and summing it, **with multiplicities**, on the real chosen set gives 2ΣW_i t_i+nW_7≥0.

Use three more counts a6,a2,f: among t6 (resp. t2) count the actual pairs of square ≥26, and among t4 count actual Fano edges; let e be the number of actual 016 edges (all in t0). These four counts are at most t6,t2,t4,t0 respectively. Every square is even and at least14, and 18,24 are absent (at those values a double is impossible, and the unit layers are absent). Reading the congruence and the native minimum gives this lower bound on the genuine sum of squares, where coordinates are ordered as (t0,...,t8,a6,a2,f,e):
~~~
C=(30,26,22,32,28,38,20,28,32,14,14,−14,−14).
~~~
For example a product-zero pair is at least30 unless it is a genuine 016, and neither a repeated residue nor an antipode is counted as a Fano. The actual number of expensive pairs is
~~~
Z=t0+t1+t3+t4+t5+t7+t8+a6+a2−f−e.
~~~
Indeed in the diameter range used these are exactly the other classes, besides the specially split product-two and product-six classes. The wedge row from above gives 2b e−n binom(b+1,2)≤binom(n,2)+2Z for every nonnegative integer b, by summing binom(deg,2)≥b·deg−binom(b+1,2).

The verifier encodes the displayed rows as Ax≤B, adds the genuine repeated-residue budget 2t7≤n(d−1), f's known cap, x≥0 and Σt=binom(n,2). Four tiny rational linear combinations certify Cx−n²R_j is strictly positive in the impossible cases:
| j | allowed Fano pairs | proposed n | strict excess |
|--:|--:|--:|--:|
|12|4|33|49124/8435|
|12|0|32|18104/8435|
|13|3|17|5562169/249620|
|13|0|16|893114/62405|

All larger sets contain one of the forbidden sizes. Thus the genuine caps are **32/31 at j=12 and 16/15 at j=13** (the second bound if there is no disjoint genuine Fano). No numerical eigendecomposition, LP solver, radius approximation or independent-fiber assumption is used by the certificate.

## Final global price

Use the [weighted-clique reduction](https://github.com/mxym/math/commit/dfbc3318d133cea50b5caca6d262f95de90ae206) on the real positive-edge graph, for which R is exactly the unweighted sum of physical pair prices. On two axes the probability objective is bounded by 51/4, or 48/4 without Fano, using 7≤j, z≤14. A positive four-clique requires six j≤16 with total at least 92, so all j≥12, at most two j≤14. Those two edges form a bipartite graph and take at most 1/4 of the pairwise product mass. All are priced ≤32, and the other four edges ≤4. Its objective is at most 4(3/8)+(32−4)/4. On three axes the earlier Fano-pricing rule gives z all zero, at most one nonzero entry bounded by 14, or (if all three supports avoid the Fano, forcing Σj≥36) an entrywise bound (14−a,14−b,a+b) for integers a,b≥0 with a+b≤14. Try all physical densities 7..16 and maximize the relaxed prices using **one common** root surcharge 7(Σj−33). For each price triple a,b,c the exact elementary triangle quadratic maximum is max(a,b,c)/4 if twice the maximum is at least the sum, and otherwise abc/[2(ab+bc+ca)−a²−b²−c²]. The verifier's finite rational enumeration gives the stated joint coefficients (using the weaker no-Fano caps only in the whole no-Fano stratum is safe). Multiply by the square of the real physical line inventory L≤334/223 and round down. No attainment or lower bound for R is asserted.

Run `python3 -I -B verify.py`; no dependencies.
