# Every edge supports at most six cost-21 directions at rank 38

Zhang, Yongxian

The four seven-word orbits surviving the elementary modular rank-six screen were listed in the [previous septet paper](../2026-12-21-septet-two-orbits/README.md). Two were already excluded there. We now exclude **both** remaining orbits (the 2,880-element rank-six and 960-element rank-five types). Consequently m≤6 at every edge also at rank 38. At graph ranks 40 and 42 m≤6 was already known; the bound is now uniform over the three candidate ranks. This is a pointwise bound. It does **not by itself** reduce the previously proved graph-wide 8,060 population ceiling, since θ=4 can still support six directions and saturate the prior linear bound. This is not a graph nonexistence result.

## Known frame and individual triples

Use the θ=6 monoparity, disjoint-cycle, four-crossing model and word convention of the [last-octet paper](../2026-12-21-rank38-last-octet/README.md). As in the septet paper form the 41 blocks consisting of the 27 individual root/wing stations and fourteen unsigned three-site blocks, the positive and negative dark halves on each of seven marked cycles. The known compressed projector Gram is G=27 diag(N)−9E+NNᵀ for vectors √63 Π1_B; retain the 39 blocks omitting indices 2 and 25. The exact matrix R satisfies R I=D Id on that principal Gram I; D=103,683,510 and 515,970 in the two cases. Thus these base vectors are independent.

We need only the marked dark station columns, no Z or unmarked exterior assumptions. A candidate for a station of sign σ in cycle j is specified by its nonmate two-site X and Y neighbor sets; the four signs must agree after the Y reversal, and the X/Y transferred mate conflict is impossible. For each i≠j the −4 direction equation at the site determines its signed contact difference (Σ_Y s_i−Σ_X s_i)/2; the four-crossing sign rule makes this its exact contact magnitude with the appropriate half. The total cannot exceed 6 other-cycle dark neighbors. The site's two own-cycle neighbors both have sign −σ. Thus the entire vector g of 39 block inner products is known: 1−9 adjacency at singletons and 3−9 d_C+27[site∈C] at signed-half blocks. Its necessary single-station projection inequality is gᵀRg≤28D. Every test is integer.

For each fixed signed half select every possible unordered triple of such individual footprints whose X-pairs partition its six required X sites and whose Y-pairs partition its six required Y sites. This is necessary because every wing site has just one dark parent per cycle. There are no repeated footprints in a physical half. Generating the complement of the first two disjoint X/Y pairs lists every possible triple exactly once; in particular no cyclic order is prescribed.

## Resolve one six-cycle, then fit each other half

For the orbit (0,3,5,6,10,12,17) choose both halves of line index 1; for (3,5,6,9,10,12,17) choose line index 0 (all indices start at zero). Each side has 40, respectively 70, allowed triples. Select both triples independently. A labelled alternating 6-cycle on them has bipartite adjacency K3,3 less a perfect matching. **All six** permutations of that missing matching are tested.

For fixed signed halves append the first two sites from each triple (four individual station vectors) to the independent old frame. For any added sites x,y, their mandatory Schur residual entries, scaled by D, are
`D(27[x=y]+1−9[x~y])−g_xᵀ R g_y`.
All four-by-four Schur matrices must be positive semidefinite, whether or not their four rows are independent. For a second signed half on a different cycle, enumerate each of its allowed triples U. Between U and the resolved six-cycle T there are exactly **two** edges, with prescribed sign-column and site margins: the row sums into each signed half of T and column sums from each T vertex are the previously computed d_C at those sites. The code tries each pair of distinct edges with these exact margins. A pair x∈U,y∈T with more than 2−[x~y] shared neighbors already visible in the wings is impossible. No choice depending on unobserved stations is fixed.

Append the first two of U to the preceding four new stations, using the selected incidence matrix between the new triples. The resulting six-by-six Schur residual **must be PSD and have zero determinant**. Indeed the original −4 space has dimension 44, while we have 39 independent base vectors: any six further residual vectors lie in a space of dimension at most five. This argument never presumes the first four additional vectors are independent and involves no assumed one-dimensional residual. Thus if for some other signed half all its possible triples and all their contact patterns fail, this resolved six-cycle is excluded. We do not require choices for different second halves to be jointly compatible, so it is a relaxation.

| physical word shape | full labelled C6 choices | invalid individual half | invalid 4-site Gram | no fitting other half | survives |
|---|---:|---:|---:|---:|---:|
| 0,3,5,6,10,12,17 | 9,600 | 4,200 | 5,200 | 200 | 0 |
| 3,5,6,9,10,12,17 | 29,400 | 0 | 29,200 | 200 | 0 |

## Exact replay

Run `python3 verify.py 0 3 5 6 10 12 17` and `python3 verify.py 3 5 6 9 10 12 17`. NumPy is used only for bounded integer arrays; matrix inversion uses fractions and all minors use integer Bareiss elimination. Positive definite leading principal minors suffice; if any leading minor vanishes the code tests **every** principal minor for PSD. No floating-point pruning or random representatives are used.

