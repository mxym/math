# Double-H shadows are actual charge-two zero-class 236 marks; the complementary seventh coefficient is at most 8,318

Zhang, Yongxian

All assertions apply at every mod-seven rank, in particular to 38 and 42. Let H be the seven-point shore in the [real +3 weight-fourteen theorem](https://github.com/mxym/math/commit/3631e6ab2d74bb11131cfe4bf6ec2b1dc61b372f): a center p in two triangles, four leaf vertices on those triangles, and two adjacent connectors, each seeing one leaf from each triangle in complementary ways. Let h count **all actual induced H subsets**, not just the ones having an opposite shore. Let g range over actual integer charge-two fields with graph equation Ag=−4g−4·1, with at most one count per positive-charge vector (do not also count its negative). Then, writing k_g for the number of H with g_H=g, we prove
```
 g_H=(A−3I)1_H−1      is a true signed-unit 236 of zero seven-class;
 Σ_g k_g=h≤4,158,    k_g≤3;
 N⁺₁₄=Σ_g k_g(k_g−1)≤8,316.
```
In particular `N⁺₁₄≤6 C_-^(unit,zero)(2,36)` and `N⁺₁₄/2≤C_-^(unit,zero)(2,36)+2#{g:k_g=3}`, where the C counts true positive-charge marks once. Every paid field is disjoint from the familiar edge-generated 236 family: on an edge xy the field d_x+d_y has value 2 at both endpoints and is not unit. These are incidence prices, not claims that every unit 236 carries a shore.

This explicitly bounds the previously free actual coefficient of the [complementary rank-56 lattice](../../complementary-rank56/README.md):
```
 x₇⁺ = 2+N⁺₁₄ ≤ 8,318.
```
The result does not assert the existence of a triple class, or an exclusion of any whole rank.

## The physical shadow on 99 sites

Label H as follows: p=0; triangles 012 and 034; connector 5 adjacent to 1,3,6; connector 6 adjacent to 2,4,5. For a pair of H sites i,j let R_ij=2−A_ij−#common neighbors in H. These exact residual quotas are one on the seven pairs
```
 (1,4), (1,5), (2,3), (2,6), (3,5), (4,6), (5,6),
```
and zero on all others. Their graph is triangle-free, so no outside station can see three H points. There are exactly seven distinct double-parent stations (one for each pair), 62 single-parent stations and 23 blind stations, because 7·14−22=76 incidences leave H. Inside H the degrees are four at p and three elsewhere. Therefore g_H has +1 at the seven double-parents, −1 at the six noncentral H sites and the 23 blind sites, and zero at the remaining 63. Its sum is −22 and its square 36. The SRG identity A²=12I−A+2J gives its claimed graph equation. More concretely,
```
 g_H=− Σ_(x∈H) d_x−1,       d_x=(3I−A)e_x.
```
The generating stations and constant have zero auxiliary seven-class, so this lies in the genuine native zero-class stock even without a saturation assumption. Equivalently this is the convolution by the original integral station marks, not just a formal ternary configuration.

## Equal shadows determine actual opposite shores

If two distinct H subsets have equal g, their indicator difference is a nonzero real +3 eigenfield with equal sign cardinality 7−|intersection|. An intersection of at least two contradicts the [six-site minimum](https://github.com/mxym/math/commit/d57b56e18322936b90e09be29cf0ceaa0e55a027). An intersection of one would make either H with one site removed a triangular prism, but it then has at most 11−3=8 edges, fewer than the prism's nine. Thus they are disjoint. At each site in one H, the opposite H must then supply its internal degree minus three: one at its center, zero at all six other sites. The sole cross edge therefore joins centers. Conversely two actual opposite H shores have the same shadow by their genuine +3 difference. Every oriented integral +3 vector of squared norm fourteen is counted once by an ordered pair of equal shadows.

All distinct centers in one shadow class are adjacent in the original graph. Four such vertices are impossible since an adjacent pair would share at least two others. This yields the exact moment identity and k_g≤3. Each H is uniquely determined by a choice of its center, two of the seven mate pairs in that center's neighborhood, and one of two cross pairings of their four leaves: the two connector candidates are the unique common neighbors of the paired leaves other than p, since leaves in different mate pairs are nonadjacent. Check their required adjacency and no extra edges if reconstructing a shore; for an upper bound there are at most 99·binom(7,2)·2=4,158 opportunities. The same bound follows by rooting the connector edge: an edge uv lies on at most twelve squares (each neighbor of u other than v and their unique cap yields at most one remaining corner). A square's edge opposite uv has a unique triangle cap. In any H with uv as connector edge, two such squares must have the same cap p. At most two squares can have any one such cap, since p and u are nonadjacent and have only two common neighbors. Hence at most six H per edge, over 693 actual edges.

## Physical structure of the charge-two payment

On the 29 negative sites of g_H, the six noncenter H sites form a **whole connected component**, the theta graph of cycles of length four sharing edge 56. Indeed at each negative site the number of positive neighbors equals the number of negative neighbors by the charge-two equation. Its positive neighbors are exactly the two (for 1,2,3,4) or three (for 5,6) double-parents of the residual pairs containing this site. Its two or three internal neighbors among the six thus already exhaust the entire negative adjacency budget. In a triple class this demands three disjoint such components and an actual triangle of zero-valued centers. For a fixed g, each such component admits at most one compatible center: the cap of the edge of either branch away from the connector is unique. A general unit 236 with a theta component is not asserted to be in the image.

## Low modular coefficients from true inventory

Let A_j^(7) count **nonzero vectors** of weight j in the full modular eigenspace Ah=3h over F₇, not projective lines. Write F for the number of actual unoriented Fano roots, D for the number of unordered disjoint anticomplete prism pairs, and M for the actual complementary charge-two cost-20 stock as defined in the [cubic-tail dictionary](../../complementary-rank56/tail-budget.md). The [full small-mod-seven classification](https://github.com/mxym/math/commit/75e65d68a3f7edcf25c0db77473a641bd07f44e5) and physical roots above give the exact counts
```
 A₁₂^(7)=6D,   A₁₃^(7)=0,
 A₁₄^(7)=6F+3N⁺₁₄,   A₁₅^(7)=6M.
```
Each actual line has six nonzero scalar multiples. At weight fourteen the Fano and double-H kernels are disjoint geometries, with double-H contributing once per unordered pair. At weight fifteen the old full modular test leaves only the orientation with six positive units, one positive double and eight negative units, up to scaling; its ordinary representative is an actual +3 field. Its unique double center recovers it from its modular line (choose the unique single-unit class of multiplicity six to be +1), and subtracting from (A+4I)e_center gives exactly one of the true (2,20) labels in the cubic-tail dictionary. Conversely each such label supplies this exact 15-site representative at its doubled center. No extra integral −4 lift condition enters these full-code counts.

Run `python3 -I -B verify.py` for the H residual geometry, component and inventory arithmetic. All classification inputs are linked above.

Independent standard-library cold replay: PASS.
