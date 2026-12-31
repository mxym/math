# The physical Fano four-contact graph is triangle-free at rank 38

Zhang, Yongxian

For any selection of F actual unoriented Fano axes of a Conway SRG(99,14,1,2) at station 7-rank 38, join axes of absolute scalar product four. **This graph contains no triangle.** Thus its maximal clique has at most two vertices, and the missing pair count satisfies

    m₄ ≤ floor(F²/4),     m₁+m₂ ≥ C(F,2)−floor(F²/4) = τ(F,2).

This applies to every induced subset and every palette. It is a consequence of Mantel's theorem, not a claim that the graph is bipartite. Without any genuine neutral 024, the all-rank [Fano pair inventory](../2026-12-31-fano-monochromatic-four-cap-six/) rules out absolute products 1 and 2; hence **F≤2** in that case.

The rank-free conclusion is also useful: if three distinct actual Fano axes do make a four-contact triangle, their three pairwise support intersections must be **one and the same physical square**. We do not eliminate that repeated-square configuration at arbitrary rank. Rank 38 excludes it separately by the published three-arm and all-heavy theorems referenced in the upstream chart. The all-rank [negative-triangle exclusion](../2026-12-31-fano-no-negative-four-triangle/) gives a simultaneous orientation with all three products +4.

## Complete input

The [three-field chart generation](../2026-12-31-fano-four-clique-cap-four/) is independent of the later five-clique test. Each of the three aligned pairwise intersections is an actual signed K₂,₂. Either the same square occurs twice (in which case all three fields contain it), or all squares are distinct. In the latter case the chart enumeration uses two complete signed binary Fano diagrams on a common anchor, then all choices of the two distinct marked squares of the third diagram, and all possible adjacencies to the 24 labeled anchor sites. This portion of the upstream calculation is valid **at every rank**. It gives 15,565 complete signed induced graphs on the union of the *three supports*, not just a set of abstract Gram matrices: 6,314 on 31 sites, 9,251 on 32. The published upstream raw SHA256 is enforced before use. Neither an extension to a fourth field nor any five-clique assumption is used below.

For each input encode a site's three signs by ternary digits, and individualize/refine the colored underlying graph. Also permit all permutations of the three fields and simultaneous sign reversal. These relabelings preserve every physical condition below. Keep the lexicographically least (ordered color sequence, adjacency rows) across the permitted transforms: 1,390 distinct induced graphs. The verifier records the orbit and original anchor/role label of every input chart, and checks its digest. Completeness needs only that equal retained keys represent isomorphic signed diagrams, not that every possible symmetry was identified.

## What the unnamed sites must do

Fix any one diagram, of size M. For each field i write Pᵢ,Nᵢ for its signed shores, Sᵢ for their union, Wᵢ for its 15 blind vertices. Every exterior station sees either no vertices of Sᵢ or one of each sign: there are 50 choices per field. Enumerate all triples of choices agreeing on every overlap. Taking their union gives the *entire* M-bit neighborhood word, since all M sites belong to the union of the supports. A named site is already known to be blind for i precisely when it is not on Sᵢ and its complete row has no neighbor in Sᵢ. Thus identifying its Wᵢ-membership does not assume anything about the unexposed graph.

Filter a word if it would exceed the common-neighbor capacity 2−adjacency at two named stations, or at the new station paired with a named one. Apply the named portions of each blind-neighbor bound, and prohibit being simultaneously blind to a pair whose common-blind quota is already exhausted. For clarity, if s=1_S and w=1_W, then As=2(1+s−w); the SRG identity A²=12I−A+2J gives Aw=3(1−s−w). This proves blind independence, no blind neighbor on S, and exactly three on every other site. Moreover for a four-contact pair, u=|Wᵢ∩Sⱼ|=|Wⱼ∩Sᵢ| is 0 or 2 according to its actual pair type. Comparing ⟨Awᵢ,sⱼ⟩ with ⟨wᵢ,Asⱼ⟩ gives 30−3u=30+2u−2|Wᵢ∩Wⱼ|; hence the exact quota is 5u/2.

For each surviving word introduce a nonnegative integer multiplicity. Impose:
* total multiplicity 99−M;
* degree 14 at every named site and common-neighbor count 2−adjacency at every named pair, subtracting the already named contributions;
* exactly 15 blind sites per field and exactly 5u/2 common blinds per pair of fields after subtracting named sites;
* the remaining neighbor count in each Wᵢ at each named site given by Awᵢ.

A word of weight ≥3 has multiplicity at most one, or two actual exterior sites would already have ≥3 common neighbors. All other multiplicities are initially bounded above by 99−M. These are only *necessary* constraints; no edges between two unnamed sites are prescribed.

## Exact closure

Every row is a nonnegative integer identity. Propagate lower and upper bounds on each coefficient using the remaining target and current attainable interval. A target outside that interval terminates the node in contradiction. When a remaining target exceeds the current row minimum by exactly one, branch on every still-increasable variable of coefficient one by increasing its lower bound by one. This covers every integral completion; a branch limit, width limit or missing suitable row returns **open** (never a contradiction). At depth limit 24 the full calculation has 648,581 exterior words over the 1,390 charts, 68,462 visited integer nodes, **zero** open charts. No LP tolerance, external solver, modular-rank cut or random choice occurs. It follows that no three aligned genuine Fanos with distinct pairwise squares can exist.

**Reproduce.** With a standard C++17 compiler and Python 3, run `python3 -IB verify.py` with the upstream packet in its default adjacent published directory, or supply `--upstream /directory/of/previous/packet`. A hash-pinned restart, `python3 -IB verify.py --raw /path/to/fn6positri.raw`, reruns the entire new proof. Use `--workdir /tmp/fano-triple-check` to retain the orbit map, canonical charts and every exterior word.
