# No active ordinary edge is uniformly fourfold

Zhang, Yongxian.

Suppose the hypothetical SRG(99,14,1,2) has station rank 38 and **no ordinary light pair** (two ordinary 016 axes meeting on a full square and having absolute product two). D is the ordinary axis count, b₄ is their unordered absolute-four pair count, and L is the number of physical edges used by at least one such axis. No other marking is excluded. Then every active edge has an occupied square of occupancy **at most three**. More quantitatively,

    260 b₄ + 177 L ≤ 7680 D,        23 b₄ ≤ 608 D.

Let k,m be the number of active edges and number of ordinary axes through any actual station x, and let P be the sum of binomial(occupancy,2) over full squares through x. Then 130 P+177 k≤960 m. These bounds are not exclusions of the 673 endpoint.

## The local incidence system

Fix an active edge pq. Its 12 exclusive p-neighbors are matched into six mate pairs by their own adjacency. Each axis through pq has p positive, q negative after orientation. Its other three negative tips at p lie in the 12-point set and are pairwise nonmates. No two such triples share two tips (the axes would then have three common negatives). Thus 3t≤60 for t axes on the edge. Such an axis has two or three internal squares through pq by its fixed ordinary support. Call it peripheral in the former case; write y for the number of peripheral axes on the edge. Of its three extra tips, two or three are *full*: together with q and p they belong to an actual square on the axis. Each full tip labels a unique square by the prescribed codegree two. A tip of a through-axis that is not full is private and occurs just once: two axes containing q and the same extra negative tip must contain the same full square. We use the [rank-38 same-shore and common-edge product rules](../2027-01-02-fivefold-ordinary-edge-packing/README.md).

Let cⱼ count the number of j-occupied squares through pq, s=Σcⱼ. On these s labels, the t axes are distinct blocks, y of size two and the other t−y of size three. Each pair of labels is together in at most one block. The remaining y private tips are distinct. In particular Σjcⱼ=3t−y, s+y≤12; the blocks use 3t−2y distinct full-label pairs, bounded by binom(s,2)−max(0,s−6), and all original triples use 3t distinct pairs of used labels, bounded similarly with s+y. Dually, Σ binom(j,2)cⱼ≤binom(t,2). Any two such axes sharing a full label have product +4; if they share none, their product is 0,1 or 2.

Here are the remaining elementary filters, stated so that the small integer search is reproducible. A full label of degree j has j+d distinct full-label neighbors in the block system, where d of its j blocks are triples. Hence d≤min(j,t−y,s−1−j), and d≥max(0,j−y). Summed across all labels, d totals 3(t−y), and the peripheral incidences total 2y. On any chosen i labels, the sum of their degrees j+d in this simple pair graph is at most i(i−1)−2max(0,i−6) plus the sum over outside labels of min(i,j+d). Use the largest i values of j, lower-bound their total d by what cannot be assigned outside, and use the individual upper bounds outside. No sufficiency of a graphical degree sequence is assumed. On a block of size μ=2,3 the j values of its distinct labels satisfy Σ(j−1)≤t−1, because every counted partner is different. Enumerate these size-μ multisets subject to available labels; the maximum number of labels of any given size in one such multiset, times the number of blocks of that size, bounds its total appearances. This is a necessary marginal test only.

At a fivefold square, apply the [fivefold wing bounds](../2027-01-02-fivefold-edge-wing-budgets/README.md). There is at most one fivefold on the edge. If r of its sources are peripheral, its other 10−r full wings exhaust all full labels except for the fivefold label and possibly the mate of that label. Put o=t−5. Each outsider hits two or three wings with distinct sources; the x outsiders hitting two all use the one remaining mate tip. If x≥2 this tip is full and has occupancy x (so x≤4); if x=1 it may be private or full; if x=0 it is unused. With I=1 if that tip is full and 0 otherwise, necessarily

    y=r+(1−I)x,   s=11−r+I,   H=3o−x=Σⱼ₌₁⁴ (j−1)cⱼ−I(x−1).

Here H counts all wing-source/outsider heavy incidents. Impose the published upper bounds on o and H by r, and note that no other square on the edge has occupancy above o+1 (at most one of the five sources belongs to it). The quantity δ=Σ j(4−j)cⱼ is strictly positive when a fivefold occurs: its own term is −5 while the 10−r neighboring squares alone give at least 8 even when counting each deficit only once. Without a fivefold, δ is nonnegative and is zero precisely in the all-four case.

## The last four pure designs

The scalar checks above allow δ=0 only at (t,y,s)=(13,3,9),(14,2,10),(15,1,11),(16,0,12), with every full label of degree four. In all four cases s+y=12. On the s labels write H for the y peripheral pairs and G for the graph of pairs never used. Then G is disjoint from H, contains a matching of size at least s−6, and

    deg_G(i)=s−9+deg_H(i).

Indeed the full-label pair degree is 8−deg_H(i). The t−y central blocks decompose the edges of the complement of G∪H into triangles. These data need only contain every physical possibility; our enumeration can retain multiple copies.

* At s=9, G has three edges and contains a matching of size three. H has the identical degree vector and is edge-disjoint, so their union is a six-cycle with alternate H,G edges. The remaining three labels are unrestricted. One initial pattern gives all **18** decompositions.
* At s=10, H consists of two disjoint edges or a two-edge path. Try all G edges among the three/four marked H vertices. Every other vertex has G-degree one, so remaining marked degrees are completed with distinct leaves; the unused leaves are paired. Up to naming this covers all G. Enforcing the required matching leaves **16** templates and **420** triangle decompositions.
* At s=11, H is one edge ab. In G its endpoints have degree three and the other nine vertices have degree two. The marked vertices lie in one component by parity. Suppress its degree-two paths: there are either three a-to-b paths, or a single such path with one cycle at each endpoint. The remaining components are cycles. Enumerate all lengths, requiring simple graphs and excluding the edge ab in G. After the matching test **26** templates and **692** decompositions result.
* At s=12, H is empty. G is cubic and contains a perfect matching. Subtract such a matching, leaving cycles of length at least three. Try every cycle-length partition, then every perfect matching avoiding the cycles. Taking matching orbits under rotations, reflections and swaps of equal-length cycles does not discard any graph; no unique choice of a perfect matching in the original G is assumed. There are **410** templates and **10,832** decompositions.

The decomposition generator branches on one uncovered pair, tries each available triangle containing it, and stops only after covering all pairs.

## Signed six-dimensional test

For each resulting design, a full label gives four distinct axes mutually at +4. Orient all axes at p throughout. Choose any such set; the implementation chooses one with few undetermined cross entries for speed. The first three have Gram 5I+4J over F₇, inverse 3I+3J, determinant 5, a nonsquare. By the [square-determinant six-dimensional neutral space](../2026-12-20-rank38-337-seven-common-pair.md), their perpendicular complement is a nondegenerate ternary space of nonsquare determinant and can be written as 2ab+c². The fourth axis has products (4,4,4) with the three. Its projection coefficients are (6,6,6); that projection already has its full residue norm 2. Its residual is either zero or a nonzero isotropic vector. In the latter case it can be chosen (1,0,0): take an isotropic hyperbolic partner with scalar product one (subtract half its norm times the original vector), then rescale the remaining square-norm perpendicular line.

For each other axis enumerate its three products v with the first three and all 343 residual coordinates (a,b,c), retaining

    3v·v+3(Σv)²+2ab+c² = 2 (mod 7).

Its product with the fourth is 6Σv or 6Σv+b in the two residual cases. On any pair of candidate rows their product is

    3v·w+3(Σv)(Σw)+aB+bA+cC  (mod 7).

At every test the allowed residues are exactly {4} on block intersection and {0,1,2} otherwise. Branch on a remaining axis with the fewest candidates, keep all compatible values on every unassigned axis; no symmetry pruning of those subsequent domains is used. The finite test eliminates all 18+420+692+10,832 designs. Therefore no active edge is uniformly fourfold, and each active edge has a square of occupancy at most three (the cited wing bound handles edges on a pentad as well).

## Coupling to the entire graph

With δ=0 removed, the preceding primal integer enumeration proves on every remaining (t,y,c) row

    65δ+21t−57y ≥ 354.

Each occupied square has four edges; Σj nⱼ=20D and 2b₄=Σj(j−1)nⱼ. Thus Σδ=4(60D−2b₄) over edges, Σt=32D and Σy=16D: each axis has 16 peripheral and 16 central edges. This gives the first joint inequality. At one station the corresponding sums are 2(15m−2P), 4m and 2m (at a support site two incident edges are peripheral, two central). This gives the pointwise linear inequality. More sharply, minimize the sum of edge deficits over k rows with those latter two totals, using the [ordinary through-star bounds](https://github.com/mxym/math/commit/c4df2d6e0c677dd66f41cb052eec999fa8983476). The bound used on m for k=4,…,14 is 1,0,3,6,8,11,15,19,23,23,23. The resulting maximum of P under this necessary DP, also using P≤binom(m,2), satisfies 23P≤152m. Summing across all stations gives 23b₄≤608D. Empty stations contribute zero.

Reproduce with `python3 -IBu verify.py` (Python standard library, C++17; no external inputs). The program regenerates every missing-graph template and triangle decomposition, runs both fourth-anchor cases and checks the integer price over all remaining physical rows. No numerical feasibility assertion is used.

