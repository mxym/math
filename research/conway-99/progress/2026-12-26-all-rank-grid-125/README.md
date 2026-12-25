# Two balanced triples cannot coexist: at most 125 true grids

Zhang, Yongxian

**Theorem.** Around any central grid in the [full-row component setting](https://github.com/mxym/math/commit/5f8ddafd2006cca1305d3c04151e1768c33d8e14), there is at most one balanced triple. Consequently an SRG(99,14,1,2) has at most **125** induced nine-vertex rook grids, at every rank (previously 126). This is not an exclusion of the SRG. A balanced triple means three actual six-site prism components, one in each of the three row colours, whose two complementary sets of rows are both grids. All counts below are necessary constraints on actual vertices, not average or fractional capacities.

**Reproduce:** `python3 -I -B verify.py` in this directory. Uses Python standard library and a C++17 compiler called `c++`. No downloaded data/solver, external Python package, floating point or search time limit. At most four replay processes run concurrently. A parent theorem supplies the six core shapes; its exact anchor-table generator is included here.

## Mark the original layer before taking symmetries

Fix the first balanced triple. Its central grid Q and two outside grids are three disjoint layers of a 27-site core Y; each of its three row colours is also a nine-site grid. Each outside site has three distinct Y-neighbours, one in each layer and in each colour. The [27-site anchor theorem](https://github.com/mxym/math/commit/ca92b7dc6d4b4f44cb50cb0e444df55eb9b6e0a7) gives six normalized cores and respectively 4,36,36,324,56,64 possible full 72-site anchor inventories. Crucially its normalization could swap the original central layer. We test each of the three choices on every inventory, and quotient the **marked** pair (inventory, distinguished layer) only by the explicit label permutations stabilizing its core. The respective 12,108,108,972,168,192 marked inventories have 7,63,57,270,28,13 representatives (438 in total). An independent row-colour permutation, layer permutation and common column conjugation act as in the linked proof; the checker verifies each orbit stays in the unused labeled set. It then renormalizes the marked layer to layer zero: replacing t at (s,r) by c[root,r](t) preserves all edges and makes its three column maps identity. The exterior sites are individually named by their unique three-anchor sets A(x).

For an exterior pair x,z a possible edge must satisfy (a) |A(x)∩A(z)|≤1 and (b) for each y∈A(z) there is still room for z as an extra common neighbour of x,y and vice versa. Explicitly |N_Y(y)∩A(x)|+1≤2−1(y∈A(x)). This is just the SRG common-neighbour equation before selecting any other exterior adjacency.

## Disjoint component case: the other 63 sites must partition into nine sevens

If a second balanced triple shares no component with the first, either of its two actual outside grids U is disjoint from Y. Its parallel rows have the three different Q colours; each contains one site anchored to each column of that Q row. Since U is an equitable nine-grid, every site of Y touches it once. Enumerate its nine outside vertices, one per Q site, requiring their anchor triples to partition Y and each within-row edge to pass the necessary pair test. There are 294,713 such row-ordered selections. The first row sets column names; try both other arbitrary column permutations. Across all orientations 858,960 pass the corresponding edge tests.

The other 63 outside sites must each have exactly one U neighbour. Each u∈U needs seven such neighbours (four neighbours inside U, three in Y, total degree fourteen). For each y∈Y the number of its seven whose anchor set contains y is specified exactly:
```
d(u,y) = 2 − 1(y∈A(u)) − |N_Y(y)∩A(u)|
           − #{w∈U : w~u and y∈A(w)} .
```
For a prospective member x of the group assigned to u, test also the pairwise edge feasibility above and, for every z∈U, the condition
```
|A(x)∩A(z)| + 1(u~z) ≤ 2−1(z=u).
```
Here u~u is false. Finally no two members of the same group may share two anchors: their common neighbour u would be a third. The algorithm enumerates the subsets satisfying all 27 exact margins with these prohibitions. For every incidence position it chooses the demanded zero, one or two available members, propagating exhausted margins and excluding incompatible pairs. If a margin is negative or has insufficient available members, that branch is impossible. Among the 858,960 orientations, 857,225 fail some local necessary test, including the existence of the seven-site groups. In every one of the remaining 1,735, no pairwise disjoint choice of one group per u exists. Nine disjoint groups of seven are exactly what is required to cover these 63 sites. This closes the whole disjoint case.

## Shared component case: two complementary grids are required

Distinct balanced triples cannot have two common components, since an aligned pair uniquely determines a completing triple. Suppose they share the component of colour a. In each layer s=1,2, the fixed row S=(s,a,*) lies in one grid of the second balanced triple. Each of its other two rows consists of three **new** vertices, of the other two Q colours. In each new row the three vertices have different anchors in the appropriate Q row (one of each), and they match the three different sites of S. Their complete anchor sets across the row are pairwise disjoint: two sites adjacent in this row already have their row mate as unique common neighbour. Between the two new rows the cross matching is forced by their common S-column. Their six anchor sets cover each site of S twice and have no overlap elsewhere between distinct rows; otherwise an outside site of this nine-grid would have two neighbours on it. Exhausting this construction over the 438 representatives gives 37,151 candidate single shared grids.

Write U for the six *new* sites in the shared grid. Exactly 24 of the 72 outside sites touch S (eight per site, with no repeats), including all six selected. The other 18 already touch the grid and cannot have any U neighbour. Each of the 48 sites not touching S must have exactly one U neighbour. Each u has three neighbours in Y and three in the other five new sites, so must take eight of the 48. Use precisely the same formula d and prospective common-neighbour constraints as above, now summing only over the six new sites U; the three S sites are already in Y. Of 37,151 single grids, 32,070 fail locally and 4,939 more fail the full six-by-eight partition. Only **142** single grids survive this projection. The paired rows of the second balanced triple require one of these for each s, with the same a and the same rooted 72-anchor inventory. There are **23** matched pairs.

### All 23 required pairings fail

For such a pair the 27 old and 12 new sites have completely known adjacency. Within each new colour the two rows are triangles joined by matching the same Q anchor (the transverse parent grid). Between the two new colours, for each sign s only the rows matching the same S column are adjacent: their prism components in the two colours are perfectly matched, and the six edges accounted for by these two row matchings exhaust it. All edges to Y are already fixed by the 72 inventory. Four of the 23 give a negative residual common-neighbour count inside this 39-site core.

For each of the remaining 60 exterior vertices x its original A(x) is known. It can acquire only one or two additional neighbours among the twelve: each of the two transverse new parent grids (central Q row and its two new rows) must be met exactly once, and the twelve sites partition between these two grids. If x has the other Q colour, two are needed; otherwise one. List all subsets of one or two sites meeting those two grids and the two shared grids exactly once, taking original Y-neighbours into account. For each resulting footprint F enforce |N_39(y)∩F|≤2−1(y∈F), and for every pair i,j in F require a positive remaining common-neighbour demand. Then for every pair i≠j in the 39-core exactly
```
2−1(i~j)−|N_39(i)∩N_39(j)|
```
of the sixty footprints must contain both. The minimum is the number of exterior sites forced to contain the pair; the maximum also includes each site at which some choice contains the pair. Equality at the minimum deletes the optional inclusions; equality at the maximum forces them. In all **19** cases these elementary integer propagations alone produce a contradiction, with no branch needed. This proves that even the shared-component case is impossible, without identifying a single-grid projection solution with a real graph.

## Whole-graph consequence

Let u,v,w count the isolated, paired and triple-full components of six-grid lines (matching adjacency), n=u+2v+3w. Let D be the sum of 4−g over the ordinary lines, where g is the actual grid count at the line. The [isolated tariff](https://github.com/mxym/math/commit/3a6d97b868d917d1a14c694b46943d697be9714b) is 41. For a triple-full component, the exact thirty-line price in the [component proof](https://github.com/mxym/math/commit/5f8ddafd2006cca1305d3c04151e1768c33d8e14) is 90−6b where b counts balanced triples; now it is **at least 84**. For a paired-full component that proof gives ≥70−2d−3b, with d≤3 actual third-colour prisms, hence now **at least 61**. Their charged ordinary lines do not overlap across components, so D≥41u+61v+84w. Using D=924+2n−6G, 3D≥594−6n, and the previous G≤126, exhaustive nonnegative integer arithmetic (n≤231) leaves no G=126. Thus **G≤125**, at every rank.
