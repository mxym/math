# The high cross-height of perpendicular ordinary two-edge contacts

Zhang, Yongxian.

In an SRG(99,14,1,2), suppose genuine 226 is absent. Let f,g be perpendicular ordinary 016 axes with four common sites inducing two disjoint graph edges, and write S,T for their unsigned supports. Then **(1_S^T A 1_T − 16)/2 is 10 or 12**, and hence the mutual product of their length-one centered canonical 127 midpoints is respectively 5/14 or 1/28. These two midpoints are perpendicular to both ordinary axes. In particular this necessary restriction applies to every perpendicular four-contact ordinary pair in the absence of genuine 018 and 226, regardless of rank or any other palette. It does not assert that a remaining pair occurs.

Use the identities, notation, exact ordinary 8+8 nucleus and 1,820 named exterior high catalogues in the [low cross-height theorem](../2027-01-02-ordinary-two-edge-low-cross/README.md). That theorem, without any missing-shell premise, leaves only k=10,12,14. Here we exclude k=14.

## Fully named prefix before the high-end restriction

Name the four pins p,r,s,q in sign order (++),(+−),(−+),(−−); pq and rs are edges. The independent ordered embeddings of the pins into each ordinary nucleus have 38 types after shore-preserving automorphisms. The 1,444 ordered double types reduce to 210 by independent sign reversals and exchange of the two fields. The full finite group action is regenerated and checked, rather than inferred from counts.

For each pair, name the two ordinary supports simultaneously, taking their common pins to be identified physical vertices. This gives 28 known vertices. Any vertex belonging privately to one support has either zero, one or two neighbours in each shore of the other, with equal counts. Enumerate every such 0/0, 1/1 or 2/2 footprint, retaining all fixed common-pin incidences. The program propagates row symmetry, the exact upper bound of two minus adjacency on known codegrees, and independence of the exterior highs. It also uses the four true root 127 receipts

    W_x = d_x − f(x)f − g(x)g

at the four common pins. Each is genuine by direct inspection of the two common edges, and all its positive sites are named. The [no-226 positive-edge reflection](../2026-12-29-127-reflection-zero-cap/README.md) shows that these positive graphs are matchings with negative caps. The [all-rank negative forest theorem](../2026-12-21-127-all-negative-paths-stars.md) permits only isolated sites, paths on at most four sites and isolated three-leaf claws in the negative graph. All these tests are inherited by induced subgraphs. The required final negative degree of a named negative site is its number of positive neighbours minus two. For e positive edges the negative edge number is 5+e, and the count of common zero neighbours of nonadjacent positive pairs, with the pair distinguished, is 17−5e−Σ binom(d_negative,2). In particular e≤3. At e=3 the deficit calculation in the cited reflection proof also forbids a zero-cap touching any matched positive endpoint and forbids an isolated negative adjacent to either isolated positive. These restrictions are applied exactly to the literal receipts, not to an uncorrected population.

The two supports determine every named row once these footprints are assigned. The complete traversal has 379,703 nodes and 175,714 matching-filtered complete named graphs, with zero budget exits. Of these, 5,285 have k=14 (cross adjacency count 44); only these are handed to the exterior filter. As in the low cross-height proof, enumerate the named high catalogues separately for each support, subtract the known exterior footprints, bound each remaining footprint by its maximum available capacity over all compatible catalogues, and join the two restrictions on the four actual pins. A union mask of size at least three has multiplicity at most one. Use all required named degree and pair-codegree residuals and the actual high/blind census, including the two high neighbours of each support site and the four blind neighbours of a high. For every W_x the outside negatives are exactly the exterior neighbours of x. They have final negative degree equal to their visible positive-neighbour degree minus two. Reject excess over the negative forest/wedge bounds and reject a zero cap of a positive edge. The e=3 refinements above are applied also to each hypothetical outside column. Separate per-footprint maxima only enlarge the actual possible populations.

Among the 5,285 high graphs, 3,648 pass the catalogue and literal-receipt tests, 993 the individual column-capacity tests and **473** the integer bound propagation on those rows. Every limit in the initial complete-support search is an error, not an exclusion; the replay requires all 210 runs to have zero exits. The exact ordered 473 graphs are then reconstructed, without a stored graph list.

## Additional high-end rows

For k=14 the four independent sign choices of canonical 127 sums

    U = Y_f^ε + Y_g^δ

have charge two and squared norm 44 by the earlier identities. Their positive double sites are exactly the common exterior highs HH, independent in either ordinary geometry. Their negative doubles among named sites are determined literally by those formulas; denote the four known negative-double sets by K_ε,δ and their union by K. Every common exterior blind BB is also a negative double, independent of the two sign choices.

There can be at most two HH sites. Three are independent, and subtracting their three station fields would give charge minus one of squared norm 44+81−108=17, below the charge-one minimum.

If two HH sites occur, subtract their two station fields from any U. The result is neutral norm 44+50−72=22, hence genuine signed-unit. Every site in K must consequently be adjacent to at least one of the two highs; equivalently the number of HH sites missing any fixed named site in K is at most one, also valid with zero or one HH.

For any individual HH site z, subtract d_z from U. The resulting charge-one norm-31 field can contain at most one negative double. Indeed adding the two station fields at a pair of negative doubles has squared norm 31+36−48=19 for an adjacent pair, and 31+50−48=33 for a nonadjacent pair; the latter charge-three field has an entry +1 and so cannot meet its mass 33. Thus any hypothetical HH column must see all but at most one of the named sites of each K_ε,δ. If a column misses one of those named sites, then every exterior BB must be adjacent to it, otherwise the same charge-one norm-31 field would contain a second negative double. A high sees exactly four blinds in either ordinary geometry. Subtract the known blind neighbours in each geometry from four, take the smaller residual R, and get BB≤R whenever that column is used. Since the HH footprint has at least three bits, its multiplicity is zero or one. If Bmax is the smaller of the two unfilled blind populations, the linear upper row

    BB + (Bmax−R) x_column ≤ Bmax

follows whenever R<Bmax. The census adds the conditional BB row when a candidate misses exactly one named double in at least one of the four sets, together with HH≤2 and the per-site missing bounds. It need not delete columns which miss more than one named double in some set: retaining such columns only relaxes the necessary system. No absence of 230,125,024 or 018 is used in these high-end rows.

The other exact matrix rows are total population 71, all positive named degree/codegree residuals, high/blind and incident-high counts, and for each W_x its exact remaining sum of final negative degrees. All matrices are regenerated, not supplied as trusted LP output.

## Strict bounded-population proof

A column population x_j is an integer in its nonnegative multiplicity interval. Equalities may have arbitrary signed integer multipliers, and upper rows only nonnegative ones. At a leaf with current integer bounds l_j≤x_j≤u_j and combined column coefficients c_j, feasibility requires

    Σ_j min(l_j c_j, u_j c_j) ≤ combined right-hand side.

Every listed leaf gives a strict positive violation; the checker recomputes the entire integer sum. A branch at a column j and integer k checks both x_j≤k and x_j≥k+1, covering all integer possibilities. There is no floating acceptance or solver call in the verifier. The compressed price shards contain only JSON integer trees and dense integer multipliers, decoded with the Python standard library. Their entire decoded JSON digest is checked. The complete matrix stream and physical front are checked independently by exact digests.

Run `python3 -IBu verify.py` using Python standard library and GNU C++17. No external input or saved named board file is required.

Cold replay totals: 473 matrices, 260,362 exterior columns, 1,857 tree nodes, 1,165 strict price leaves, 366,698 nonzero integer multipliers, maximal tree depth 16, and minimum positive gap 1. The physical front and matrix digest have also been reproduced by the earlier uncached host enumeration.
