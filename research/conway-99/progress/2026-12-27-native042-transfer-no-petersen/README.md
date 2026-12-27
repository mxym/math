# No Petersen component: physical 042 transfer girth at least six, and a bad-prism budget for triple axes

Zhang, Yongxian · 2026-12-27

In a hypothetical SRG(99,14,1,2), the physical 042 transfer graph has **no five-cycle**. With the [previous exclusions](../2026-12-27-native042-transfer-girth/) its girth is at least six (forests permitted). This excludes the entire Petersen five-cycle alternative, not every transfer component or the host graph.

## Why the earlier bad-prism theorem applies exactly

Take two six-site prisms P,Q. Their native 339 images are g(P)=−1−D1_P with D=3I−A. The graph marks used in [Nongrid prism classes](../../rook-array-exclusion/bad-prisms.md) are sums of point vectors with Gram C=D+J/9. With t=1_P−1_Q we have Jt=0 because both prisms have six vertices. Consequently if g(P)=g(Q), Dt=0 and hence Ct=0, so the squared distance of their graph marks tᵀCt vanishes; the actual real Gram vectors are equal. Conversely equal marks imply Ct=0 (pairing with all point vectors), thus Dt=0 and equal images. This is equivalence for actual equal-size physical prisms, not an identification of arbitrary formal labels, positive/negative orientations, or arbitrary codewords.

A good prism is exactly one for which its three rung caps make a triangle: the unique possible grid completion uses those caps as its remaining parallel line. If the positive triple of a native prism image is independent, all its prism preimages are therefore bad. The [unconditional no-three-equal-bad theorem](../2026-12-20-no-three-equal-bad/) states that a single physical graph mark contains at most **two** such prisms. It assumes no finite-field rank, Fano absence, or automorphism. Its proof uses the [forced cap grid](../2026-12-20-triple-class-cap-grid.md) and exhausts 15,051 labeled-core representatives under three prism permutations and face-sign reversals, 14,770 retained nonnegative pair budgets, 43 surviving marked cores, 344 B-designs and 224 nonempty local U-profile systems; none has a feasible global U system. The [later shorter at-most-three argument](../2026-12-22-native-C339-prism-fibers.md) does not supply a three-prism example, and is a weaker necessary bound on the very same population.

For this application we reran the complete previously published integer checker, not just a copied total, from repository snapshot `ecdc63fa33edcfdfa596454e2949fe4890a48ac9`. Its consecutive first-bin shards were:
```
               assembled    nonnegative    B cores   designs    U lists    global
 [0,4)             4432           4420        12        96         72          0
 [4,12)            1963           1845         0         0          0          0
 [12,23)           3615           3524        23       184         88          0
 [23,240)          5041           4981         8        64         64          0
```
The [published independent alternative certificate](../2026-12-20-no-three-equal-bad/verify-weights.py) checks 224 positive target scores against 18,240 nonpositive columns. No extra rank was introduced by this mark comparison.

The [five-cycle classification](../2026-12-27-native042-transfer-pentagon/) now concludes the proof: a five-cycle would give an entire Petersen component, with at least four distinct true native 339 images having independent positive triples and **three different prism preimages each**. Even one such image contradicts the previous theorem by the mark equivalence above. There is no need to assume that an unrestricted norm-39 vector comes from a prism.

## Global counting consequences

Write H_i for physical un-oriented 042 axes with i actual anticomplete-triangle representations. On the whole graph let Π be its number of prisms, G its number of literal rook grids, B=Π−6G its number of bad prisms, V its non-grid doubly prism-covered physical squares, b₂ its number of bad-prism mark classes containing exactly two prisms, and g₂ its number of literal triangles contained in exactly two grids. Then
```
 H₃ ≤ 2 b₂ ≤ B−2V,                2 H₃ ≤ 2 b₂ + g₂ ≤ B−2V+g₂ .
```
In fact each transfer edge is a pair of same-image prisms; distinguish good edges (the common cap triple is a triangle) and bad edges (the image is nonliteral). The sharp bad-class theorem gives exactly b₂ bad edges. The [single-edge-cap inverse](../2026-12-20-private-cap-edge.md) supplies at least 2V singleton bad marks and therefore 2b₂≤B−2V. Every good edge corresponds to a pair of prisms completed by the same literal root triangle T. Every grid containing T gives exactly one such prism with caps T, so the number of good edges whose root lies on exactly two grids is g₂. This counts edges of the transfer graph, not separately their endpoints.

At a triply represented vertex, its three possible pairs of representations cannot all be admissible (two prisms completable at a common root). If two are admissible their roots **both have grid degree exactly two**, by the [physical good rectangle and bad diagonals](../2026-12-27-two-prism-opposite-physical-receipts/#inverting-an-unoriented-receipt-into-roots). Thus every H₃ vertex uses at least one bad edge end, proving H₃≤2b₂. Let m₁ count H₃ vertices with just one bad edge end. Each consumes two of the 2g₂ low-root good edge ends, so m₁≤g₂. Counting bad ends again gives 2b₂≥m₁+2(H₃−m₁), as claimed. For example the [high-root opposite-block inequality](../2026-12-27-042-four-no-common-grid-root/) can use
```
 B12+2B22 ≤ min(B−2V, floor((B−2V+g₂)/2)) +196F+20U ,
 B22 ≤ 196F+20U .
```
These are physical stock budgets only, not a rank exclusion. In any one nontrivial transfer component with m degree-three vertices, l degree-one vertices and E33 edges having both ends of degree three, the girth improvement also gives
```
 (m+l)(3m+l)/2 ≥ 9m+l+8E33.
```
For each central edge uv, its two endpoints, the other neighbors on both sides, and their forward neighbors are all distinct by exclusion of cycles of lengths 3,4,5. Summing these two-sided radius-two counts over central edges gives Σ_v d_v² + 2Σ_{uv}(d_u−1)(d_v−1). In particular a component with no degree-one vertices has at least 14 vertices.

To replay the prior finite computation, from the older proof directory run `OPENBLAS_NUM_THREADS=1 python -IB no-three-equal-bad.py` (or pass in turn the four displayed half-open endpoint pairs). In the present directory `python -IB verify.py` checks the shard totals, small endpoint-budget formulas and the cubic threshold; the bridge and the cycle conclusion are theoretical.
