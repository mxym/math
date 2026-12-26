# An independent endpoint proof of the 121-grid bound

**Scope reconciliation (2026-12-26):** The pre-existing rank-independent [63-grid theorem](https://github.com/mxym/math/blob/main/research/theory-2026-12-13/conway-99/grid-bound-63/README.md) is stronger numerically. This note is retained for its alternative argument and any distinct structural statements, not as a new numerical grid bound. See [reconciliation](../2026-12-26-reconciliation-grid-bounds.md).

Zhang, Yongxian

In any hypothetical SRG(99,14,1,2) the number G of induced nine-vertex rook grids is at most **121**, at every rank. We exclude the entire 122 endpoint, including the previously open no-triple-full cases. This is a whole-graph bound on grids, **not** an exclusion of the 99-vertex graph.

## The integer field at exactly 122

The [121 triple-full bound and 122 universal bound](https://github.com/mxym/math/commit/d03107c9afaa77d96bd935b7eaed39c9fa10b133) leave only G=122 with no triple of matched full triangles. Full means a triangle on six actual grids; five grids cannot occur. The full matching components are cliques on one, two or three lines. Write u,v for single and pair components and n=u+2v. Put L=A−3I, f for the number of fulls through a point, q for the number of grids there, and φ=q−11. The existing [integral field theorem](https://github.com/mxym/math/commit/79510ea3bed8a2ed47446c205d0e804de5d5cce4) gives
```
φ=2f−s,      Lφ=1,      Σφ=9,
s≥0,      Σs=6n−9,      Ls=−1+2Lf .
```
All fields are integral, f≤2 and s≥2 at double-full points. Thus φ≤2 everywhere and φ≤0 off the union of full lines. The ordinary deficit D=192+2n satisfies 3D≥594−6n, D≥41u+66v by the [physical isolated and paired tariffs](https://github.com/mxym/math/commit/f29673e043d36d18fdf26aa9ce2bc6a5cb8d4817) (using only the original stock of 30 rows for the 66 price). These leave exactly (u,v)=(2,0),(0,1),(3,0),(1,1),(4,0),(2,1),(0,2),(3,1),(1,2),(0,3).

## Every paired grid needs at least six units of negative field

Let a two-full grid Q have full rows X,Y, ordinary third row C on r≤4 grids, and let the three columns have grid counts of sum t. The [same 90 aligned-edge argument](https://github.com/mxym/math/commit/d03107c9afaa77d96bd935b7eaed39c9fa10b133) applies *without* fullness of C: the only row input for that count was the ternary triangle-sum law for the three row colours, and this holds for two marked parallels by [third-row saturation](https://github.com/mxym/math/commit/0b0eaf58fda2dc4cfe842de866f7a82792dc702a). The unique-anchor argument for the four corners of a one-point intersection and the column cost use no further fullness. Hence the number N₁ of one-point grids is still ≤54−3t. The other grids sharing a complete line with Q number 2·5+(r−1)+(t−3)=6+r+t, not 12+t. Therefore
```
Σ_Q q = 9+3(6+r+t)+N₁ ≤81+3r≤93,       Σ_Q φ≤−6 .
```
In particular Σ_outside Q φ≥15. If n≤4, all the other n−2 fulls together can contribute at most 6(n−2)≤12 positive units outside Q, by φ≤2 and nonpositivity elsewhere. This eliminates every pair-containing case with n≤4.

## The overlaps do not supply enough negative mass

For two different pair components with grids Q_i,Q_j, their supports cannot coincide since a doubly marked support with both directions containing at least two fulls is [impossible at 122](https://github.com/mxym/math/commit/d4f4cc1f0c0308ea32d53662ae81e06b09256f1f). Thus the intersection is empty, a singleton, or an entire line, by physical nonedge closure. We show the sum of negative parts max(−φ,0) across their overlap is at most **eight**.

At a singleton overlap x on any full, q(x)≥6. If it is not on a full, the two ordinary third rows C_i,C_j meet there. These are distinct, since their supports share only that one site. Their saturation forces a [further actual grid on their two crossing directions](https://github.com/mxym/math/commit/200acd2ad90dfecd62c58de97b9bbe061e3279b4), different from Q_i,Q_j since otherwise the latter would share the other third row. Thus q(x)≥3 and the cost is at most 11−3=8.

For a common line it cannot be transverse to both marked directions ([common transverse obstruction](https://github.com/mxym/math/commit/d4f4cc1f0c0308ea32d53662ae81e06b09256f1f)). Nor can both component pairs have the same ordinary third line: for a full H of another component, ⟨1_H,L1_Ci⟩=1, whereas for a full of the same component the product is 3 (matched lines). This follows from L1_Qi=1 and ⟨1_H,L1_F⟩=1 on each of its two fulls F: distinct nonmatched fulls are either disjoint with one edge or meet once with four adjacency incidences. A full cannot be a member of different full matching components, or equal to a nonfull third line. Finally a common line C_i transverse inside Q_j is impossible: the two full Q_j rows each meet C_i and thus must be contained in Q_i by the [external third-row theorem](https://github.com/mxym/math/commit/3f4a08ce989154709c100b093d7be3548aa4659b), contradicting the claimed intersection. Consequently the shared line is a **full** in one pair, transverse to the other. At the two points where it meets the other's full rows there are two distinct full directions: each belongs to six grids and at most one grid contains both, hence q≥11. At the remaining point q≥6. The *entire negative part* along the common line is at most five. This proves the eight bound in all geometries.

Over k=2 or 3 distinct coupled grids, the total φ on their union is therefore ≤−6k+8·binom(k,2). Indeed each extra multiplicity of a site can overcount negative mass only. If its multiplicity is m, (m−1)≤binom(m,2), including at a common point of all three. In the (u,v)=(1,2) case the sole other full gives at most 6 additional positive units, resulting in −12+8+6=2<9. In (0,3) every full is in that union, giving at most −18+24=6<9. These are contradictions to Σφ=9.

## One pair and three isolated fulls

Here n=5 and Σs=21. Let m be the number of *incidences* of the three isolated full triangles on the paired grid Q. Outside Q there are 9−m full incidences (with multiplicity). Since Σ_out φ≥15 and φ=2f−s,
```
2m+Σ_out s≤3 .
```
Thus m≤1 and outside Q there are at most three odd sites. Modulo two the true identity for s gives (A+I)s=1. Every q₀∈Q has ten exterior anchors in its fibre. Any one exterior site w has at most two points of this fibre in its closed neighbourhood. If w belongs to the fibre these are w and its unique triangle mate at q₀; otherwise its neighbours in the fibre are common neighbours of w,q₀ and there are at most two. An even s(q₀) would therefore require all ten fibre sites to be covered by the at most three exterior odd sites, which can cover at most six. Hence s is **odd everywhere on Q**. Every exterior point now sees even closed-neighbourhood multiplicity from the exterior odd sites, because its unique Q anchor already contributes an odd count. Such an exterior odd site w cannot exist: its closed neighbourhood has 14 exterior points (15 minus its unique Q anchor), whereas each other odd site's closed neighbourhood meets it in at most three (adjacent centres give the two centres and their unique cap, nonadjacent centres at most two). The other at most two sites cannot cover its required 14 points a second time. Hence s is **even everywhere outside Q**.

For any of the three isolated fulls T, write E_T for its exterior neighbours. L1_T=1_ET−1_T. Its pairing with f is −3+4·1=1 because all four other fulls are nonmatched to T. Thus s(E_T)−s(T)=⟨Ls,1_T⟩=−3+2=−1, in particular s(T)≥1. If m=1, the even nonnegative exterior mass is at most one and so zero, but at least two of these fulls are entirely exterior. If m=0 all three are entirely exterior; there is at most one exterior site with positive s, necessarily of weight two. All three fulls would have to pass through it, impossible since f≤2. This closes the final paired case.

## All isolated fulls: direct integer propagation on the full-line union

Only n=2,3,4 entirely isolated full triangles remain. Their induced union U is a very small completely named graph. Each pair of full lines is either disjoint with a single cross edge or meets at one point. In the latter case there are no other cross edges besides the four incidences at the shared point because each edge has a unique cap. For each unordered pair record this binary choice and, on each of its two lines, the distinguished site (the intersection or the end of the unique cross edge). On a line with n−1 incidences, the only label information modulo its own site permutations is their set partition into at most three nonempty blocks. For n=4 there are just five partitions of the three labelled incidences. All 2⁶·5⁴=40,000 patterns are expanded with line identities fixed. No global automorphisms are imposed. Glue each designated common point and add the internal edges and named unique cross edges. Reject collapsed triangles, sites on three fulls, wrong intersection/cross-incidence counts, and overspent named common-neighbour budgets. The forced relations specify every edge in U. For n=2,3,4 respectively there are 2/2, 64/20, and 40,000/1,492 raw/admissible input patterns.

On U initialize h_i=2 as an upper bound for max(φ_i,0). Outside U, φ≤0. For a point with φ_i>0, the true equation Aφ=3φ+1 requires 3φ_i+1≤Σ_{j∼i,j∈U}h_j. Therefore the following simultaneous **integer** update preserves that upper bound:
```
h_i ← min(h_i, max(0, floor((Σ_{j∼i,j∈U} h_j−1)/3))).
```
Every run stabilizes by monotonicity of nonnegative integer coordinates. On each of the 2+20+1,492 admissible induced union boards it stabilizes at the **zero** field. Thus φ≤0 everywhere, contradicting Σφ=9. This final computation uses only elementary comparisons on at most twelve vertices and can be replayed by `python3 -I -B verify.py`; no solver, symmetry of the unknown graph, or numerical bound is used.

All G=122 macros are now excluded, so the [earlier G≤122](https://github.com/mxym/math/commit/d03107c9afaa77d96bd935b7eaed39c9fa10b133) improves to **G≤121**. No graph is constructed, and no impossibility of the whole graph is inferred.
For a shorter independent route to the same universal bound, with additional equality rigidity, see the [180-edge direct proof](../2026-12-26-elementary-grid121/README.md). The present endpoint argument and its independent cold replay remain available as an alternative certificate.
