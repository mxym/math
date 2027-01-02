# Rank 40: at most twenty Fano axes from real station incidence

Zhang, Yongxian

On every palette at station rank 40, **F ≤ 20** for genuine unoriented Fano axes. This rules out any selected 21, not the rank or the existence of the graph.

Use the [rank-40 finite model and affine stars](../2027-01-02-rank40-fano-twenty-nine/), the [fiber identity](../2027-01-02-rank40-fano-26-star-cover/) and [no strong four-cycle](../2027-01-02-all-ranks-fano-no-four-cycle/). As before, write C for strong adjacency of the 150 residues, H for the 50 blocks of ones of size three, x for the selected residues and y=xᵀCx. Each fiber contains at most one selected residue. Put z=(C+7I−2H)x. Each fiber of z sums to n, while its total squared deviation from n/3 is 14(y−n²/3+5n). At n=21 this gives y≥42.

* If y=42, z is identically seven. Every selected residue has degree two. A fiber with one selected representative has required neighbor counts (2,9,9) in the order with the selected representative first; an empty fiber requires (7,7,7). Try all four affine center orbits with two arms and both full two-stars. For each partially assigned fiber, try all three choices of its occupant and the possibility of no occupant, rejecting choices whose required degrees are outside the forced and still available neighbor-direction bounds.
* If y>42 then y≥44. A vertex has at least three nonleaf neighbors: otherwise every vertex of degree d≥3 requires d−2 distinct leaves, contrary to Σ(d−2)>0. Try a center of degree 3, 4 or 5, selecting any three arms and their full stars of sizes 2–5. The [previous real-Gram search](../2027-01-02-rank40-fano-real-21/) explains this cover. The generator rebuilds 4/12/22/11 rooted orbits with 2/3/4/5 arms and their 22,148 distinct affine images, transports satellite stars, and enforces the triangle and four-cycle tests. Include/exclude search away from these stars only uses necessary degree, fiber and partial-star conditions. An emitted mask does not stop the tree.

For each named surviving set, lift residues 0,…,6 to real products 0,1,2,−4,4,−2,−1, with diagonal 14. Test the resulting oriented Gram M for positive semidefiniteness by integer elimination. The remaining test concerns **actual stations**, not just lattice vectors. The [physical Fano pair classification](../2026-12-20-norm14-all-intersect-orthogonal-ten.md) (also [the support moment table](../2026-12-31-fano-venn-cubic-native/)) gives |supp f_i ∩ supp f_j|=|M_ij| for distinct selected directions: the nonzero absolute contacts are 1, 2 or 4. Hence at any shared station the coordinate-sign product is sign(M_ij). In particular, every actual station has a membership subset T on which the edge signs are products of vertex signs. Include the empty set. These necessary patterns are exhaustive without a bound on how many axes can pass through a station.

For each remaining switched/permuted Gram key, the supplied integer coefficients c, a_i and b_ij satisfy both
~~~
c + Σ_{i∈T} a_i + Σ_{i<j in T} b_ij ≥ 0 for every balanced T,
99c + 14 Σ_i a_i + Σ_{i<j} |M_ij| b_ij < 0.
~~~
Summing the first inequalities over the 99 actual stations gives the second left-hand side and is impossible. The verifier chooses an arbitrary first sign + for each pattern; all other signs are determined and every extension is checked for pairwise consistency. Its Gram-key routine applies only sign switches and simultaneous index permutations: two equal encoded lower triangles are literally the same switched/permuted matrix, whether or not the routine identifies *all* equivalences.

|Root degree|Closed star assignments|Search calls|Finite visits|Distinct masks in run|PSD masks|
|---:|---:|---:|---:|---:|---:|
|2 (equality)|1,116|29,062|0|0|0|
|5|321,838|10,767,415|2,634|315|22|
|4|2,574,122|97,908,087|9,482|2,579|131|
|3|4,540,761|116,430,382|4,745|4,745|137|

All **24** physical Gram keys are strictly excluded, using 45,667 balanced subsets in total and a minimum negative-target gap of 20,932. Run `python3 -IBu verify.py` with Python standard library, a C++17 compiler and the twenty-nine package alongside (or give its directory as an argument). The input stars, finite sets and station prices are checked from scratch; no LP solver or numerical tolerance is used in replay.

As a direct substitution of F≤20 into the fourth inequality of [the rank-40 three-stock chart](../2027-01-02-rank40-three-ledgers-710/), the positive-charge 337 population is at most **37,700** without a palette restriction.
