# Rank 38: two-site marked theta certificates, not requiring a Fano field

Zhang, Yongxian · 2026-12-20

Assume a strongly regular graph (99,14,1,2) of Seidel rank 38 over F7. In the native rank-38 marking conventions, set
- A = N018 + U026 + U337,
- B = U020 + U024 + U125 + U127.

Here each U is the actual number of unit fields of the displayed charge a and cost t; neutral signs are both counted, positive charges only at the displayed sign. In particular U026 is the unit neutral population, not all raw fields of cost 26. N018 = U018. C028 is the number of actual **zero seven-class**, neutral cost-28 fields (both signs), not the entire norm-28 shell nor an extension average.

|quantity|all rank-38 graphs|if no norm-14 field at all|
|---|---:|---:|
|A, lower|2362|2490|
|B, lower|826|1010|
|A+B, lower|6504|6643|
|C028, upper|43666|42230|

The first column does not assume any Fano field exists. Rank 38 excludes zero-class norm-14 fields by the existing result, not necessarily other seven-classes. Only the second column assumes total N014=0. No rank or graph exclusion follows from these inequalities alone.

**Native conventions and dependencies.** Begin with the repository's original 205-column, 295-equation graph site chart (rank 184), including the Fourier/Fricke transform for rank 38, and the rank-independent bound N014 ≤414; use the zero-class exclusion C014=0. For every nonisotropic selected type, the true unit count is 344 times the folded mean; at an isotropic raw type G=344W−343C. The four raw-to-unit subtractions are the ones in original_site_populations.py. The code vendors the dependency files needed to regenerate the 21 homogeneous base coordinates and all one-site slacks. The 36 named dependency supplies only the universal twelve-element type set; no rank-36 test is run. See the repository's [native chart](https://github.com/mxym/math/blob/main/research/conway-99/unpublished-neighbor-sieve/shared-norm-18/original_site_populations.py), [previous three-family cut](https://github.com/mxym/math/commit/9a68112659da500be78375a00eae508194410f6e), [previous four-family cut](https://github.com/mxym/math/commit/c96cfc8345b6ecd382efca1a329af666a649dad6), [Fano bound](https://github.com/mxym/math/commit/bd2e9cbe839c096a1d1400d8405f918473d6706d), and [original-Fano exclusion](https://github.com/mxym/math/pull/280). Two included slacks, whether used or not, are the published unconditional 2U226+3N16≤5544+3U127 and 9N18−4972N16≤646800.

## Two sites and exact shell equations

Average over ordered pairs (u,v) with adjacency epsilon=0 or 1 (u≠v). Let E_{k,l}, with the charge/cost, relation, and W or C sector understood, count fields with values (k,l) divided by the number 99d of pairs; d=84 or 14 respectively. W uses the same extension/class normalization as in the original chart. The marginal is S_k, the existing average single-site count. Swap gives symmetry. For edges and nonedges respectively the graph-field equation Ab=−4b−2a1 and Σb=−11a give

    14 Σ_l l E_kl = (-4k−2a) S_k,    84 Σ_l l E_kl = (3k−9a) S_k.

The zero-class counts and their differences from the corresponding compatible means are nonnegative, entry by entry. For d_x=(3I−A)e_x one has d_u·d_v=2−7epsilon, d_u²=23 and b·d_u=7k+2a. Translating by n d_u + m d_v changes (a,t,k,l) to
(a',t',k',l')=(a+n+m, t+23(n²+m²)+2n(7k+2a)+2m(7l+2a)+2nm(2−7epsilon), k+3n−epsilon m, l+3m−epsilon n). Subtract 9h from the charge if needed, add h to both site values, replace the cost by t'−22a'h+99h². These translations and reversal of all signs preserve the transported counts. The orbit key is the half-open lattice parallelepiped in (a,k,l) with columns (1,3,−epsilon),(1,−epsilon,3),(−9,1,1), minimized over sign and interchange. A candidate is zero when an explicitly tested translate violates an existing one-site feasibility test; failing to find such a translate discards nothing. Residual classes are transported just as in the one-site chart since d_u,d_v are original marks.

For the shell-weighted harmonic-polynomial identities use the existing native spherical axis at u and v, in the combinations b1,b2=(1,1),(1,−1). Replace its variable 9k+a by b1(9k+a)+b2(9l+a). In the dimension-48 shell equations replace its squared norm 252 by L=252(b1²+b2²)+18b1b2(1−9epsilon), with the existing independent glue contribution added unchanged. In the dimension-44 two-cusp equations the squared axis is L/7 instead of 36. Indeed the Gram of the single graph direction is proportional to 27I−9A+J, which has diagonal 28 and off-diagonal 1−9epsilon. No spherical-design property of edges is assumed: each native directional identity holds for every fixed axis, hence also after summing over all pairs of the chosen relation. The integer version uses 7 times the scalar product and 49 times the squared axis for the dimension-44 test, clearing the common homogeneous factor 7^d. These are the ordinary degree 2..10 rank-48 and degrees 0,4,..,16 rank-44 rows.

## Physical two-site lower bounds

For each of the following guaranteed distinct original marks within its type, the table gives its nonzero levels with sizes and the numbers of **unordered** edges between nonzero levels (other entries zero). Edges touching level zero follow by the row degree 14 and its complement; ordered counts double a same-level edge. Nonedge counts subtract the directed edge table from all ordered pairs of distinct sites of the two specified levels. Multiply by the number of marks and divide by 99d for the E count. For the two cost-39 populations, combine the disjoint kinds before comparing. A coclique here is the 22-site independent set carried by its negative indicator.

|type, mark count|levels|edges|
|--|--|--|
|123, 99 single vertices|3:1, −1:14|(3,−1):14; (−1,−1):7|
|236, 693 edges|2:2, −2:1, −1:24|(2,2):1; (2,−2):2; (2,−1):24; (−1,−1):24|
|042, 8316 ordered nonedges|3:1,−3:1,1:12,−1:12|(3,−1):12; (−3,1):12; (1,1):5; (−1,−1):5; (1,−1):22|
|339, 231 triangles|1:3, −1:36|(1,1):3; (1,−1):36; (−1,−1):54|
|222, C222 cocliques|−1:22|no edge in the level|
|339, 22 C222 coclique+member shifts|2:1, −1:35|(2,−1):14; (−1,−1):49|
|353, 8316 unordered induced three-vertex paths|2:2,1:1,−2:3,−1:32|(1,2):2; (−2,2):4; (−2,1):2; (−1,2):22; (−1,1):10; (−2,−1):4; (−1,−1):55|

For an edge the 24 wings each have their same-side mate and one opposite-wing neighbor. For a nonedge the two common neighbors are nonadjacent, and each has a different mate among each of the two 12-wings. In a 12-wing, this leaves five internal matches. Each 12-wing vertex has two neighbors at the other end's neighborhood, accounting for 24−2=22 cross-edges. For a triangle each wing sees its mate and one vertex in each other wing. For a coclique+member shift the negative set is the 21 remaining coclique sites and the member's 14 neighbors. The latter supply 7 matching edges and each has three further coclique contacts: 7+42=49. Marks are distinct as in the original chart (the +2 site also recovers the shifted coclique).

For a path x,y,z the three external −2 sites are the caps on xy and yz and the common neighbor of x,z other than y. These three sites are pairwise nonadjacent: the caps are in two distinct local matches at y; the extra common neighbor cannot be adjacent to either cap because the respective cap is already mated to y at x or z. The remaining cross-terms with the positive sites now follow from their degrees. Applying Ab=−4b−6 to the −2 and −1 classes yields the final edge counts 4 and 55. The marked path fields are distinct as in the original native mark construction; for example their value-2 endpoints and value-1 center already recover the path.

## Verification

Extract [replay.tar.gz](replay.tar.gz) (SHA-256 `ec0cd269a323a2d2049bdc39e3f4656daa7bc9ff988f95ac33a4ddf5fa0f0d35`). Use Python 3.11+ and python-flint 0.9.x, SymPy. The eight final nonnegative rational identities can be checked against the packaged reduced table with Python's standard library alone:

    python verify.py

To rebuild that table from graph-independent formulas, in this directory:

    python export.py
    python sieve.py
    python pair.py 01 harm small
    python elim.py pair-01-harm.json.gz
    python verify.py

The full two-site chart has 798 homogeneous variables, 1759 equations including C014=0, exact rational rank 725, nullity 73. The incidence labels after condensation are deterministic integer orbit IDs. Echelon elimination and final equality checks are purely rational. No approximate optimization result, hidden sample graph or closed-rank assertion is used. The bundled duals have 23–36 positive rational multipliers each; C028 is even by sign reversal.
