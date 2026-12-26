# Physical 118 edges and two triangles: complete exclusion of radial family A

Zhang, Yongxian

On the selected rank-42 no-Fano determinant-49 N333=412 (M,S)=(0,1) face, impose E=C=212, |nonzero plane sites|=34, one true extra zero-residue station and rank_R K=7. If the 35-site container S induces 118 edges and exactly two triangles, **the complete radial population (0,0,2,0,0,32) is impossible**. This is the family of 2 norm-three sites and 32 norm-six sites; the additional zero makes 35. No signed orientations, symmetry, sample of a small subset of plane boards, or triangle-free assumption are made. The other radial families and other price strata are not excluded by this theorem.

### The full mother and the inner star rows

Use the [seven-mode 35-site moment and degree-mixing bound](../2026-12-26-rankfree-35-seven-deficit115/) and its [integer four-walk parent](../2026-12-26-all-minus4-six-at-least33/), as in the [117/1 physical parity theorem](https://github.com/mxym/math/commit/bf1937de4c126505f07974a1a7bab144d69f806a). The verifier reconstructs 122 moment rows, 153 degree histograms, 115 after walk, 2,272 edge-mixing arrays and 1,769 after the parity cut. Every center of odd degree isolated in both the one-common-neighbor nonedge graph R and the marked triangle edges must have a binary-silent station row; the cited true even-frame theorem implies its diagonal energy must be divisible by eight. Neither 6 nor 10 is so divisible, hence at most the extra zero point can be silent. Applying the cited defect-count bound to *all 1,769* leaves indices 6,17,18,89,131,132,140,147.

For each inside vertex i retain its actual degree d_i, full multiset of inside neighbor degrees, F_i=Σ_{j~i}d_j, the marked pairs of its neighbors (true triangles), and local square incidence. Its neighbors induce a matching (in the full graph they induce exactly seven disjoint pairs). Among pairs of neighbors, a marked pair has no second common neighbor; among the rest, either there is a second common neighbor in S (a square), or there is not. Encode the latter pairs by the edges of a simple missing graph on the d_i neighbors. Let s_i be its number of edges, ν_j the degree in it of neighbor j, a_j∈{0,1} indicate membership of j in a marked pair and ℓ_ij=d_i−1−a_j−ν_j be the number of squares containing ij. Necessarily ν_j≥(d_i−d_j)_+; its surplus is the square defect h_ij. The exact sum of all undirected defects is
```
H=(M−2e−6T)/2−4c−(Σ_edges |d_i−d_j|)/2,
```
where c counts squares and M=Σd_i². We enumerate all neighbor-degree lists, compatible missing-graph degree sequences and all disjoint marked pairs; require a simple realization avoiding the marked pairs. There is no assumption that arbitrary passing lists fit together. The code bounds the incident surplus by H (each edge at i contributes at most once), and enforces ℓ_ij≥0. The true R-degree of i is F_i−d_i²+2s_i. Its number of squares is c_i=binom(d_i,2)−s_i−t_i with t_i marked pairs.

Deleting i leaves ≥6 real minus-four fields on 34 sites (one evaluation costs ≤1). Apply the two-shore moment bound, four-walk cut, degree-threshold cuts and class parity to the actual deletion, including c'=c−c_i, M'=M−d_i²−2F_i+d_i, e'=e−d_i, T'=T−t_i. Degree histogram follows by decrementing each neighbor and dropping i. Inner star variables count centers. Impose populations, each class's actual degree-mixing incidence, reciprocity of edge colors (endpoint classes, ℓ, triangle mark), per-class counts of each triangle type, Σs_i=(M−2e−6T)/2−4c, three triangle incidences per triangle, the inherited two bounds on Σ F_i² and at most one binary-silent compulsory center. Every physical graph supplies a nonnegative integer solution.

Five mother arrays (6,89,132,140,147) have strict integer prices already on the inner system.

### Making the exterior and interior describe the same vertices

For each of the three other arrays reconstruct every exterior q=|N(x)∩S| histogram. The [true station-shell bounds](https://github.com/mxym/math/commit/e857ca4a8fd09195b099cef4b08621b3a46e94d9) give 2≤q≤6 and at most one q=6 point. The other three equations are
```
Σ b_q=64,  Σ q b_q=490−2e,  Σ q² b_q=12·35−2e+2·35²−M.
```
There are 11,11,10 exterior histograms on inner boards 17,18,131, respectively. Color the entire 99-site graph by location (in/out) and its S-degree. A full star at x records each of its 14 neighbor counts Q_j in degree class j. They satisfy Σ_{inside}Q_j=d_x and Σ_j d_jQ_j=70−d_x+12·1_{x∈S}, a direct evaluation of A²1_S. At an exterior maximum q=6, every ordinary neighbor belongs to q=2,3,4; every other ordinary nonneighbor is 3,4,5, as in the cited physical bound. Enumerate all legal lists.

Use exact class populations and directed edge reciprocity. For classes I,J of sizes n_I,n_J, sum over all 99 roots:
```
Σ_x Q_I(Q_J−[I=J]) + Σ_{x∈I}Q_J = 2 n_I(n_J−[I=J]).
```
This counts common neighbors and the edge correction for every ordered pair of distinct vertices. Introduce counts of the color triples of all 231 triangles; each I→J edge belongs to one triangle, respecting multiplicities. Exactly two triangles are wholly inside. In each center's neighbor matching, for any class subset L the number of matched pairs with both ends in L is at most floor(Σ_{j∈L}Q_j/2). The code uses all singleton and two-class L plus the entire inside and outside. Finally equate inside populations from the two star systems on the **same degree and same full vector of inside-neighbor degree counts**. Only true impossibilities are removed; no choice of a global matching, star graph, or labels is presumed.

### Exact arithmetic replay

There are five inner and 32 joint certificates, 37 in total, all strict. For a system A x=b, U x≤c, x≥0, a stored vector y has nonnegative last entries (the inequality multipliers). If every combined coefficient is ≥−g, use Σ x=35 on inner systems, 365 on joint systems (35 inner stars, 99 full stars, 231 triangles). The corrected right side y·(b,c)+gΣx is strictly negative while every coefficient after adding g is nonnegative, impossible. The replay reconstructs all matrices as integer sparse arrays from the two pinned predecessor verifiers; it checks coefficient signs, all prices and explicit overflow guards. No LP solver or floating certificate is trusted. The minimum strict margin is 2,581.

Run `python3 -I -B verify.py PATH_TO_all-minus4-six-at-least33 PATH_TO_rankfree-35-seven-deficit115` with NumPy and SciPy (sparse matrix arithmetic only in the new finite certificate check).

**Corollary for family B.** The entire checker is conditional only on the genuine 35-site degree/triangle hypotheses and a silent-center allowance of at most one; it does not use the radial populations of family A in its matrix rows. The [active extra minimum station theorem](https://github.com/mxym/math/commit/39cd63cd3f28aa386d7f8091f9e03e9b3dda282e) reduces the budget of family B `(1,0,0,0,1,32)` to one. Consequently the same 37 prices also exclude that complete radial family in the specified 118-edge two-triangle sector. Families C and D remain unrejected.
