# True 339 zero-sum triples count six-covers exactly; their unbalanced splittings number at most four

**Audit correction (2026-12-25): this package's global two-table-dependent splitting bounds, identities and 676 cap are withdrawn pending correction of the upstream six-cover certificate.** The deductions conditional on tables A/B remain conditional; those tables are no longer established as exhaustive. The earlier exact physical 339 inverse bounds that do not depend on A/B are unaffected. No graph realization is claimed.

Zhang, Yongxian

Assume the selected rank-42 determinant-49 no-Fano N=412 endpoint and (M,S)=(0,1) as in the [339 inventory theorem](https://github.com/mxym/math/commit/85840752be65cf4ca0b5b79464e69ef840c971af). There are 1,026 genuine positively charged 339 fields. Write v=g+⅓1 for their centred representatives (square 28); a splitting of v is an unordered pair of true centred 333 marks r_T=⅓1−1_T with r_T+r_U=−v. Each such pair meets at three sites. Write p_v for the number of splittings, at most 13, and J3=Σ p_v. All counts below are physical and unordered unless signs are explicitly printed.

## The same objects counted in two inventories

A **productive triangle** is a three-element set of 339 representatives v,w,u with v+w+u=0 and all p positive. Such triangles share no edges: two vertices fix the third. Their mutual products are −14. Let N_A,N_B count the six-mark double covers of each of the [two surviving tables A and B](https://github.com/mxym/math/commit/b8a94566b2845f8c2c7abefeaa0487a7f1197b07). The other 37 tables were already excluded. Then
```
N_A+N_B = Σ_productive {v,w,u} p_v p_w p_u.
```
Indeed the three independent splitting choices give six marks summing to zero and hence an exact two-cover; no repeats are possible since every two distinct marks meet. Conversely **each** table A,B has exactly one perfect matching of three overlap-three pairs: 04,15,23 in the published labels. This reconstructs the triangle; its three 339s must be distinct by their equal nonzero lengths.

At each of the 110 actual 022 axes, orient either way and write a₊,a₋ for the numbers of triple representations of its two signs with three pair intersections (3,3,5), and b₊,b₋ for (3,4,4). These are representations by sums of three marks, not distinct markers. Choosing a representation of each sign again gives an exact two-cover. In A there is exactly one 022 partition of type a/b. In B there is one of type a/b and one of type b/b (the ten partitions are replayed). Consequently, at each axis a₊a₋=0 and globally
```
Σ_axes (a₊b₋+a₋b₊) = N_A+N_B,     Σ_axes b₊b₋ = N_B.
```
In particular these are quantitative constraints on both orientations of the real joint 339/022 cover counts, not a blanket prohibition of coexistence.

## Every productive triangle has a fully unbalanced vertex and a fully balanced vertex

For a splitting {r,s} of u, exchange v,w if desired. The products of r and s against v are either {7,7} (balanced) or {0,14} (unbalanced); the criterion is unchanged if w is used instead. This follows either from r+s=−u and the true 339 projection spectrum, or directly by testing the unique matching of the two full tables. A has exactly **one** unbalanced splitting among its three chosen pairs; B has exactly **two**. Since the three splittings may be chosen independently, some vertex has *only* unbalanced splittings (otherwise select a balanced one at each); likewise a different vertex has only balanced ones. If e_v denotes the number of unbalanced splittings at v *relative to this triangle*, this also gives
```
N_A+2N_B = Σ_productive (e_v p_w p_u + e_w p_v p_u + e_u p_v p_w).
```
Across any one productive triangle all splittings use just two perpendicular residual lines: each of the two mother tables has this property, and on fixing any splitting of one vertex the choices at the other two vertices are arbitrary. To include the alternatives at the initially fixed vertex, keep one of those other choices fixed. A single pair's members have opposite signed residues.

## Actual graph bound e_u≤4

The three raw 339s are signed-unit because each has a splitting (g=−1+1_T+1_U). They sum to −1 at every site. Thus the 99 sites partition into P_u,P_v,P_w of size three each (the unique +1 lies here and the other two fields are −1), and D_u,D_v,D_w of size 30 each (one −1, both other fields zero). For an unbalanced splitting of u select r with r·v=14. Then q=v−r is a true 022, square 22; −q=w−s. It is +1 throughout P_v, −1 throughout P_w, and zero throughout P_u and D_u. On the remaining sites it has eight positives in D_w and eight negatives in D_v. This follows directly from q=g_v+1_T: neither mark splitting u meets D_u or the other two positive triples, and both contain P_u. The two eight-subsets determine q, and q recovers r uniquely.

Two such q have no opposite-sign overlap. Their products are at most eight: they use the two perpendicular lines just proved, where all products are 0 or ±1 modulo seven, and distinct 022s have absolute angle at most nine. They are distinct and cannot be antipodes because they share P_v. After the six fixed incidences, their two eight-subsets together have intersection at most two. Any six choices would have 96 incidences on 60 sites, hence at least 36 repetitions, but pairwise intersections afford at most 30. Here a site occupied t>0 times contributes t−1 repetitions, at most binom(t,2).

For five choices equality is necessary: the 80 incidences yield at least 20 repetitions and at most 20 pair overlaps. Thus every site of D_v and D_w is covered once or twice, and exactly ten in each are covered twice; call them Z_v,Z_w. Let x∈P_v, and d_i=|N(x)∩P_i|. The native field equations Ag_i=−4g_i−6·1 give |N(x)∩D_i|=2d_i−(d_u+d_v+d_w)+6+4g_i(x). As Aq=−4q, each q at x has four more negative than positive neighbours. Summing this over the five q and subtracting the D_v,D_w degrees gives
```
|N(x)∩Z_v|−|N(x)∩Z_w| = 12+3d_v−3d_w .
```
Write e_vv for edges within P_v and e_vw for edges between P_v,P_w. On summing the last identity, E(P_v,Z_v)≥36+6e_vv−3e_vw. But the three sites of P_v have only 6−e_vv common-neighbour tickets (λ=1, μ=2). Sites in Z_v use at least E(P_v,Z_v)−10 of them; the three disjoint sites in P_w use at least 2e_vw−9 by binom(d,2)≥2d−3 for d=0…3. Thus E(P_v,Z_v)≤25−e_vv−2e_vw, forcing e_vw≥11+7e_vv, impossible between two three-sets. This holds at any of the three vertices. Four is only an upper bound; attainment is not claimed.

## Consequences for the full N412 stock

Every productive triangle contains a 339 with **1≤p≤4**; no triple of 339s each loaded with five or more real intersection-three pairs can sum to zero. No productive triangle has two triangular-positive 339s: an unbalanced splitting supplies an actual q whose shores respectively contain the other two positive triples, but a 022 shore induces only a matching. The inverse multiplicity of any triangle is at most **4·13²=676**, not 13³. More explicitly, with S={v:1≤p_v≤4},
```
N_A+N_B ≤ (1/2) Σ_{v∈S} p_v (Σ_h p_h²−p_v²).
```
To verify this, charge each triangle to all its vertices in S (at least one); at fixed v the other two vertices are disjoint pairs, and 2p_w p_u≤p_w²+p_u². In particular the right side is at most (13J3·Σ_{v∈S}p_v−Σ_{v∈S}p_v³)/2. The two-cover count also vanishes if S is empty. These are constraints on actual 339/022 incidence, not an exclusion of the two surviving tables, the N412 endpoint, or the graph.

Replay: `python3 -I -B verify.py`. Standard library only; checks the two complete table interfaces, orientation-independent partition counts, and all 512 possible three-by-three cross edge sets in the final obstruction.
