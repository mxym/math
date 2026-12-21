# The all-parallel Latin orbit cannot complete the exceptional norm-28 shore collision

Zhang, Yongxian

There is no rank assumption, no shell exclusion and no symmetry assumption. Use the [published binary-nine reduction](2026-12-21-neutral-shore-norm28-binary-nine-reduction.md) and its [22-orbit H-factor catalog](2026-12-21-neutral-shore-norm28-H-factor-filter/README.md). The conclusion excludes the unique three-fully-doubled-factor orbit of the two-triangle H deck (catalog key `000020020200000-000200200002000-002000002020000`), for **every** wing population. It does not exclude all exceptional norm-28 outputs.

## Setup and an upper bound on the wing population

E is a triangle, H is a 2-factor on six sites, X is independent of size 18, partitioned into X_i of six sites each, and Y_i are three independent sets of eight sites, with links X_i--Y_i of degrees (4,3) and perfect matchings between different Y cells. The two E,H contact layer V has size 36; each V site meets exactly one vertex of E and one of H. The other 36 sites B meet neither E nor H. Both V and B see exactly three X sites: all three in X_i at a site of Y_i, and one of each X_i otherwise. Every vertex outside X∪Y sees the same number b(v) of sites of each Y_i. Write s=|Y∩V|.

For reference, the three first-moment formulas from the [wing moment argument](2026-12-21-norm28-binary-nine-wing-moment.md) are
$$\sum_E b=\sum_H b=s/3,\qquad \sum_{B\setminus Y}b=24+s,\qquad
\sum_{v\notin X\cup Y}\binom{b(v)}2=20.$$
Indeed for the second formula the 24−s Y_B sites each have five B neighbors and the s Y_V sites each have six; subtract twice the number 24−s (each Y_B site has two neighbors in Y), then divide by three. For the last identity, every pair of Y_i has two common neighbors, the six X_i contribute 36 pair witnesses, and no other Y supplies a pair. In particular s is a multiple of three and cannot be 24: if it were, the three E sites sharing sum 8 have second moment at least 7, the six H sites sharing sum 8 at least 2, and B contributes at least (24+s)−(12+s)=12 by binom(b,2)≥b−1. These contributions give at least 21>20. Together with the lower bound of the wing moment argument, 6≤s≤21.

## The doubled-cell Latin obstruction

Suppose H consists of triangles R and S. The two H neighbors of any X point consist of one member of each triangle (the pair capacity within a triangle is zero). All 3×3 possible H pairs occur twice. Suppose each of the three factors carried by X_i is a union of three doubled edges. Give each X_i color i. Then each grid cell has two X sites of a single color; each color occurs along a permutation matrix, since each X_i factor has degree two at each h. Hence the cell colors form a Latin square of order three. This is a single incidence orbit: permute rows, columns, and colors to use c=r+j modulo 3.

The two X sites in any one grid cell already share both H labels. No third vertex besides those two labels can see both. Each y∈Y_i sees three X_i in distinct cells, necessarily the three cells of that color. Thus its three cells have different rows and different columns.

Now take an ordinary site v∈V\Y, and first suppose its H neighbor lies in R. Its three X neighbors have three distinct colors. They also have distinct rows: at the incident R site the edge to v has only one cap, and at either other R site the unique H neighbor of v already accounts for one of the two common neighbors allowed. Each row can therefore receive at most one of the X neighbors. Their three column labels sum to zero mod 3, because c=r+j and rows and colors are both permutations of (0,1,2). Thus the columns are all distinct or all equal. All equal is impossible: v and that S site would have all three X neighbors in common. For a site attached to S, exchange the axes. **Every site in V∪Y sees three X points in distinct rows and columns.**

At one h there are six X sites, two in each of its three cells. Among its fifteen unordered X pairs, twelve involve distinct cells. Each such pair shares h but no second H neighbor. These 6×12=72 pairs are distinct, since distinct cells cannot share both grid coordinates. They are nonadjacent and each requires a second common neighbor. E and X cannot supply one, and neither V nor Y can do so by the preceding paragraph. All 72 witnesses must come from B\Y.

Each site in B\Y has three X neighbors belonging to three distinct cells (repeated points from one cell already share both H vertices). Its three cells cannot all be in one row or column, by the common-neighbor limit with the corresponding H vertex. Among three distinct edges of the complete bipartite grid, three pairwise incidences can occur only in a single star (there are no triangles). Hence the site supplies at most two of the 72 witnesses. This yields
$$72\le2|B\setminus Y|=2(12+s),$$
forcing s≥24, contrary to s≤21. This excludes this entire orbit. The other four H=2K3 factor orbits and the seventeen H=C6 factor orbits are not excluded by this argument.

## A useful local filter for the remaining two-triangle orbits

Inside N(h), its two H neighbors form a matched pair and the six X neighbors are independent. The remaining six V sites must be individually matched to the six X neighbors. Thus every h--v edge with v∈V has a cap x∈X_i. If x has a parallel partner x' in its X_i factor, all eight Y_i sites meet exactly one of x,x': they cannot meet both since the parallel X sites already have two H common neighbors, and both have four Y_i neighbors. If v∈V\Y has b(v)≥2, each of its Y_i neighbors must miss x (edge vx already has cap h), and so sees x'. Now x' and v share h and at least two Y_i sites, impossible. Thus a wing site of height at least two must use a nonparallel X cap. This lemma alone only gave s≥18 for the all-parallel orbit; the grid witness argument above is what excludes it completely.
