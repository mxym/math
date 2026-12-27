# A vertexwise hole bound and simultaneous payment of the original path surplus

Zhang, Yongxian

Use the notation and the same two rank-38 no-230 supports as in the four-clean-square theorem. Let N_i be the number of **unoriented physical graph nonedges** used i times as an opposite-sign pair by actual ordinary 016 lines, so n₂=N₂. There are 4,158 such slots, 84 incident to each vertex; they are used at most twice. Each 016 contributes 32 uses (at each of its sixteen incident vertices it sees **four** opposite-shore nonneighbors, with each nonedge counted at its two ends). This gives n₂−N₀=32D−4158.

**A local price.** Write k_x for the number of lines supported at x, and d_i(x) for the degree of x in the simple graph of i-fold slots. Then d₂(x)−d₀(x)=4k_x−84. Put s=16D−2079, P=Σ(k_x−21)_+, M=Σ(21−k_x)_+, so P−M=s. In particular n₂≥2P. Let T be the odd support of k−21. Its size t is odd because s is odd. For each 016 support, every vertex has an even number of support neighbours: four at a support vertex and equally many on the two shores outside it. Since the ambient degree is even, every vertex sees an even number c_x of points of T. The [odd-deficiency count](../2026-12-27-heavy-root23/ODD_DEFICIT.md) is recalled here so its domain is unambiguous:
```
14t = Σc_x ≤ Σc_x(c_x−1) = 2t(t−1)−2e(T).
```
Thus t≥9 and P+M≥9. This argument requires neither k_x≤23 nor U=0; those assumptions occurred in a different use of the earlier parity bound. We obtain n₂≥max(0,2s,s+9).

At D=130 we have s=1. If P≥6 then n₂≥12. Otherwise P=5,M=4, all nine odd coordinates have magnitude exactly one and all others are zero. The four low vertices each have at least four empty nonedges. If z denotes the number of empty edges within this group, its incident empty edges number at least z+(16−2z)=16−z≥10, since z≤6. Thus N₀≥10 and n₂=N₀+2≥12. This is a *real simple-edge capacity*, not an LP rounding. It does not exclude D=130 or the endpoint n₂=12.

**Counting simultaneous additional keys, not charging one key twice.** For a genuine 125 Y let a be the matching size on its positives and h the number of three-vertex paths on its negative shore. Its preceding unconditional floor is B(Y)≥2+δ(Y), where δ=2h+1[(a,h)=(0,1) or (1,1)]+2·1[(a,h)=(1,2)] (see the [full path surplus](https://github.com/mxym/math/commit/22d3cbc1d06f913acaa873ad3d3c5768c3d7f70a)). Define Δ=Σδ. For each actual receipt of the S simple 020 invoices we now prove **B(Y)≥4+δ(Y)**; this is *not* obtained by adding two distinct theorems without checking whether their keys coincide. For h=0 it is the companion four-key theorem. For h>0 the auxiliary verifier directly excludes the joint event B(Y)−δ(Y)≤3 on the same physical source. In the six-missing-negative projection, h is the number of negative vertices with exactly four positive neighbours: for a projected added negative this is exactly three chosen bits beyond r. In the full six-station r-link it is determined again from all eighteen actual positive-neighbour masks. The positive graph and hence a are fully named already in the input. All integer bounds, full 45-site graphs, and checked exterior obstructions are otherwise unchanged. All 55 rooted representatives, 128829 propagation nodes and 65837 original boards leave zero unresolved joint cases.

Consequently ΣB≥2A+Δ+2S for the **original** key count. Combining the same 221-coordinate price with 2S+4L022≥2 max(0,n₂−E), where E≤U counts the edge-bearing true 228s, yields
```
ΣB−A ≥ 18272+5U−2E+4(2772−g)+3h_Hoff+Δ
     ≥ 18272+3U+4(2772−g)+3h_Hoff+Δ .
```
Here h_Hoff is the global Hoffman surplus, not a source's path count h. Before subtracting 2E, the constant equals the minimum of 14894+26(259−D)+2n₂'s integer lower estimates. The prices for D=129,130,131 are respectively 18274,18272,18290; the two outer linear pieces are monotone away from this window. A plan in which the same S receipt also has a negative three-path is included in the joint test, so Δ is retained legitimately, not assumed disjoint. This does not transfer to B′ after deletions; no entire support is excluded.

Replay: `node vertex-price.cjs` and `node path-joint.cjs` (or run residues 0,1,2). The path script reads the primary verify.cjs unchanged and checks that each objective substitution occurs exactly once.