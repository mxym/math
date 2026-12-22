# The positive-edge twelve-edge grid cannot have exactly one degree-four cell

Zhang, Yongxian

This is a conditional result for the physical pure three-plus-three K4,4 relation in a no-Fano M52 maximal extension. Assume its true123 field has a positive edge, its 16-cell W grid has exactly twelve edges and maximum degree at most four. The case of exactly one degree-four cell is impossible. No conclusion concerning the independent-positive sign, all M52, or existence of the 99 graph follows from this note alone.

## Finite coverage

In units of two, the cell degrees lie in {0,1,2}, with each row and column summing to three. Enumerate any first three rows and complete the fourth by its column sums. The 144 degree matrices with exactly one high cell form one orbit under separate row/column permutations and exchanging the two parts (valid at the positive-edge sign). On this chosen matrix, 5 previously computed complete-neighborhood templates are impossible. Their supplied rooted certificates are independently replayed on the physical local cone, using the two positive-edge Nhat bounds and correctly symmetric folded half-angle costs. Enumerate all simple W graphs with the chosen degrees and distinct row/column endpoints. Discard only a completed forbidden neighborhood up to degree-matrix relabeling, or a codegree exceeding two minus adjacency on the partially prescribed graph. The obstruction persists in any completion. This leaves 16908 labeled graphs and exactly 2151 graph orbits. The canonical graph at each index is regenerated from scratch, not merely read from a list. No global graph symmetry is assumed.

## One family of integer weights tests many exact graphs

Every possible physical station has one category c: a particular W cell, one of twelve five-site within-label classes, one of the old negative core types, or one of the positive types. These categories have prescribed total populations n_c summing to 99. For a fixed canonical graph E, let P_c(E) be the necessary local profiles with that category. Their coefficients record the 36 genuinely signed neutral028 angular identities and edge caps, old-label quotas, positive and negative populations, incidence balance, the physical link matching, the exterior W-pair budgets, the remaining anomaly budget, and the W-V/V-V pair moments. For distinct W sites u,v the number of outside common neighbors is exactly 2 minus their prescribed adjacency and already known internal W common-neighbor count. The anomaly units used on W equal 1; only 5 minus 1 remain outside W. For distinct positive edges in a half the fixed chart counts an edge at a specified labeled endpoint; no additional row-orbit folding is used in this graph-level system.

The same integer row vector y can test multiple graphs even when its optimal additive normalization per physical category differs. For every realized graph E the row totals b(E), its actual profiles and its nonnegative angular-cap slacks give the necessary inequality

    y · b(E) >= sum_c n_c min{ y · v : v in P_c(E) }

provided the cap-row entries of y are nonnegative. This follows simply by summing actual station scores, not by an assumption about simultaneous realization of favorite profiles. We obtain a strict violation in the other direction for every listed graph. There are 84 shared integer vectors in the manifest, not one certificate for every graph. Their assigned index sets are disjoint and cover all 2151 indices. The checker requires negative margin individually, even for the weakest one in a group.

To instantiate many fixed graphs together without averaging away physical constraints, each profile carries a bitset of candidates in which it is admissible. If its real W neighbors include a pair with zero common-neighbor budget left, exclude that candidate. The graph induced on W neighbors of a physical station must be a matching. For a W center the mask must also equal its exact graph neighborhood. For each remaining possible internal matching, remove its matched W points before completing the local link with the other label words; a profile is retained if at least one allowed completion exists. A duplicate coefficient column takes the union of its admissible candidates. The final minimum for graph E uses only columns whose bitset contains E. Counting, hash sets and canonical labels do not identify different graph geometries in the score test.

## Replay

Use python verify.py in this folder; the standard library suffices. Individual stages are python verify.py orbits, python verify.py anchors, and python verify.py directions. Split the latter by half-open direction indices, e.g. python verify.py directions 0 1. All coefficients, bounds, minima and strict margins use exact Python integers; the checker does not call a solver or trust a saved floating-point objective.

Each within-pair class X has five vertices. For each old positive triple P, summing common neighbors of the 15 pairs (x,p) gives the additional exact equation sum_v d_X(v)d_P(v) + sum_{x in X} d_P(x) = 30. The old physical type fixes d_P(v), including at the positive and negative points. No local type or orientation is identified without replay.


## Combined positive-edge branch

This closes the last pure three-plus-three positive-edge W-grid case in the no-Fano maximal-extension reduction. The possible sizes were 8, 12, 16 after the [twenty-edge exclusion](../2026-12-22-rank42-K44-e20-positive-edge/README.md). The [eight-edge](../2026-12-22-rank42-K44-e8-grid-exact/README.md) and [sixteen-edge](../2026-12-22-rank42-k44-no-sixteen/README.md) branches are excluded for both signs. At twelve edges [degree six](../2026-12-22-rank42-K44-w12-degree-six/README.md), [zero](../2026-12-22-rank42-k44-w12-positive-uniform/README.md), [two](../2026-12-22-rank42-k44-w12-positive-2-high/README.md), [three](../2026-12-22-rank42-k44-w12-positive-three-high/README.md), and [four or more](../2026-12-22-rank42-K44-w12-extremal/README.md) degree-four cells are covered by the earlier steps in their stated scopes. The independent-positive twelve-edge branch, other M52 branches, and rank 42 as a whole are not closed by this combined result.

Independent exact replay of this archive ended with `VERIFIED 1 0 84 2151`. SHA-256 of `replay.tar.gz`: `b544623a390659a78948b79b00a9b019d0e0ff8dc18368fa7599b555e29a0fb0`.
