# Paired signs remove the 27- and 24-source matching endpoints throughout rank 38

Zhang, Yongxian

In each of the four rank-38 entries, among fifteen mutually cross-long groups of co-positive genuine 337 sources at most **eleven** groups can double. If eleven double, the switches include **at least two different true Fano lines**. Among sixteen groups at most **seven** can double. This improves the previous [12/8 limits](https://github.com/mxym/math/commit/a50b041aa7a2253bdd49ec5bc718e6e24c953869) without a missing-color condition, including for roots with bad hats.

For the actual total B of genuine 337 fields and N of same-positive unordered exchanges of radius at most eighteen,
~~~
                       7N ≥ 10B − 760,914.
                 9N + K26 ≥ 13B − 989,604,     2 K26 ≤ E7.
~~~
Here K26 counts root pairs whose *whole* short graph is eleven independent edges and four isolated vertices. E7 counts actual radius-seven source pairs. K26=0 without genuine 121, or with at most one true Fano. The first applies to the whole fourth entry; the second gives **N≥21,665** at its no-121 lower endpoint B≥91,122. Across the [seven-marker spectrum](https://github.com/mxym/math/commit/a00dc81a96d0fcedc78604fb3ce306c58bd49415) there is at most one true Fano, whence **N≥29,351 / 30,234** at B≥96,443 / 97,054. These are necessary numbers of genuine physical pairs, not a contradiction or a claim that the endpoints occur. No single class of short pairs may be substituted for N.

## Correlated flips and the high-corner veto

Choose two endpoints in each of k doubled groups and fix one member in each of the other groups. Across groups all radii are long (19..25). The switched pairs under test are short: a long internal pair would split its group in two, violating the *old* 16/17-group caps for the remaining k−1 double groups. Pick the representative in each doubled group to minimize the sum W of (r−19) on the all-long transversal. Denote the minimum by w. Let r_i be its switch radius and f_i the signed difference of the i-th two actual 337 fields, of norm squared 2r_i. The ordinary independent-switch [physical span inequality](https://github.com/mxym/math/commit/26b0b4cab0a6bac56fec6c6816c30e611d569983) bounds V=4 mean W+Σr_i by 226 (t=15) or 212 (t=16).

In sign variables ε_i=±1, the multilinear polynomial 4W has constant 4 mean W and mixed coefficient h_ij=−f_i·f_j, an ordinary **integer**. To see the sign, r−19 equals 18 minus the ordinary 337 product. If disjoint index pairs form a matching M, correlate the signs within each pair so the product times h_ij is −|h_ij|, with a fair sign per pair and independent fair singles. The linear and all other mixed terms average to zero. Every resulting transversal still has W≥w, hence
~~~
                    4 mean W ≥ 4w + Σ_(ij in M)|h_ij|.
~~~
A block of three indices with nonzero h's of magnitudes one and sign product negative permits all three mixed terms to be −1 at once, with the simultaneous global flip fair. One may similarly combine this triple with a disjoint matching.

Let a be the number of actual radius-seven switches. They are all different Fano lines: their mutual |h_ij| is bounded by 12 from the four cross weights in 0..6, less than 14. Distinct actual Fanos have nonzero ordinary product of magnitude 1, 2 or 4 by the [orthogonality exclusion](https://github.com/mxym/math/commit/0cf4967f4a3d44bd4e749cb6d6ade0d9d06f6394) and [actual angle classification](https://github.com/mxym/math/commit/a00dc81a96d0fcedc78604fb3ce306c58bd49415). Thus the Fano subgraph alone saves at least floor(a/2).

* For t=15,k=12,w≥34 the budget leaves 90 for radii plus that saving. Only eleven sevens and one eight, or twelve sevens, meet it. For t=16,k=8,w≥38 the remaining budget is 60; only seven sevens and one eight, or eight sevens, remain.
* In each of the four cases, a Fano edge of magnitude ≥2 together with a matching on the rest would exceed budget. A Fano triple with negative product together with a matching on the rest would also exceed budget. Therefore all magnitudes are one and all triangles have positive product in the h-sign matrix. Flipping coordinate orientations gives the all-positive off-diagonal matrix. The finite Gram of these a actual difference fields over F7 is, up to an overall nonzero sign, J−I (the diagonal 14 vanishes); it has rank a unless a≡1 mod7, when it has rank a−1. This exceeds six in every case, impossible for rank 38. Consequently w≤33 at t=15,k=12 and w≤37 at t=16,k=8.
* At t=15,k=11 with at most one radius seven, suppose w≥34. The remaining budget is 90, so all other radii must be at most eleven. Their finite squared norms 2r are nonzero. A present Fano is nonzero in the finite quotient, since rank 38 has no original-native 014. A set of pairwise ordinary-orthogonal directions has at most six members: nonisotropic mutually orthogonal vectors are independent; if an isotropic Fano is present, five nonisotropic orthogonal vectors already leave only a nondegenerate one-dimensional complement. Thus a maximal nonzero-product matching covers at least six of the eleven indices. Its saving is ≥3. Without a Fano, 88+3>90. With one, equality is required: the other ten radii are eight, the matching has three edges all of magnitude one, w=34 and the correlated mean attains the lower floor exactly. Every one of the eight-free-sign corners in this correlated family must have identical W=34. Consequently their eight aggregate directions (unchanged singles and the signed sums of matched direction pairs) are pairwise orthogonal: take the mixed difference of W on any two aggregate groups. Except for the one group containing the Fano, each has ordinary norm squared 16 (single) or 32±2 (matched). These are all nonzero modulo seven. Seven mutually orthogonal nonisotropic directions are impossible in dimension six. Again w≤33.

## Opposite-corner accounting

Put l_i=W(single flip i)−w≥0. Expanding W in the ordinary 0/1 indicator variables gives the exact identity
~~~
           V=4w + Σ_i (r_i+l_i) + W(all flipped)−w.
~~~
Unlike adding costs from independent tests at unrelated anchors, the l_i here all refer to **the very same minimum corner**. The final term is nonnegative. The exhaustive native chart for the above ceilings is exactly the previously published [122 mothers at t=15, 80 at t=16](https://github.com/mxym/math/commit/a50b041aa7a2253bdd49ec5bc718e6e24c953869). The included chart files are the complete rows from that proof; the optional replay below regenerates the lists from original inputs instead of trusting cached charts.

For each original z_i test every alternate of native square four, in six-digit coordinates with pair weight the least residue of four times the digit product. For each lifted r in **all** of 7..18 require native pair weight congruent to r−19 and disallow identical oriented residues at r=7 only. Keep only l_i≥0 and W(new)≤51/46, the physical fifteen/sixteen ceiling, respectively. Sort the minimum (r+l_i) at each physical slot and add the cheapest k to 4w. Over the complete sets of charts the minima are:

|groups/doubles|chart count|minimum of this lower bill|budget|unresolved charts|
|---|---:|---:|---:|---:|
|15/12|122|240|226|0|
|15/11|122|230|226|0 (minimum-corner domain justified for ≤1 Fano)|
|16/8|80|208|212|1|

The surviving sixteen-mother has w=28 and six wholly oriented axes of multiplicities 2,2,3,3,3,3. Enumerate every choice of eight changed original positions and alternate labels/radii within the previous lower bill. Identical original labels may be put in any order, so their changed entries can be a prefix with nondecreasing option indices. Every one of the 2^8 corners must have cost from w to 46. At a leaf recompute V from all corners with the true radii, not the sum of individually minimized substitutes. Exact result: 690,344 recursion nodes, 13,752 complete combinations satisfy the corner/radius necessary conditions; even their **least** V is 228>212. No true angle-five or other optional filter is needed here.

## Paying once at each root

Peel vertices of short degree at least two. A remaining graph with t components and k edges (all disjoint) has size t+k; t≤18, k≤1,4,7,11 at t=18,17,16,15 respectively and k≤t otherwise. Thus 10t+3k≤183 and 13t+4k≤238, except the latter is 239 at (15,11). A restoration adds at least two edges and one vertex, so even one restoration removes that one-unit exception. Only a whole (15,11) matching can need the price K26, and each one spends at least two distinct physical radius-seven source pairs at its own roots. A [true same-positive Fano exchange produces a genuine 121](../2026-12-20-conway-337-common-pair-midpoint/README.md); this existence does not require a one-to-one map across roots. The two inequalities at the top follow on summing over 4,158 possible positive pairs.

There is a further joint tariff with the [actual nineteen-source classification](https://github.com/mxym/math/commit/17065801f7af60d593c0694ba3fec2c9e51c7214). Set X=E10+E12+E14(native). Then **7N+X+K26≥10B−756,756**. Indeed 10t+3k exceeds 182 only at (15,11), which pays K26, or (18,1), whose unique short edge pays X if no vertex was restored; any restoration already earns a surplus of four. This is not obtained by summing two overlapping lower bounds.

### Independent replay

Run `python3 -I -B verify.py` with a C++17 compiler. For full regeneration, instead append these four paths from the same research progress tree: the original fourth-short-circle verify.py, full-fiber-price verify.py, broad-component-prices directory, and the **anchors.py** from the eight-for-eleven theorem (commit a50b041). The verifier checks its hash, reruns the complete mother generation, compares all 202 rows as normalized multisets, and then runs the same fresh C++ integer checker. No solver or external Python package is used.
