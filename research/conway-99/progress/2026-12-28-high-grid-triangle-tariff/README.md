# Count the high-degree triangles used by the global grid price

Zhang, Yongxian

Let G count the actual rook grids of a hypothetical SRG(99,14,1,2), d(T) the number through a triangle, K=Σd(T)², and H the number of triangles with d(T)≥4. At any rank, with no missing mark or prism-completion hypothesis,
```
K ≤ min(830, 794+2H, 787+3H, 785+4H, 782+5H,
             780+6H, 778+7H, 777+8H, 776+9H).
```
For example H=0 forces K≤776 instead of 830. H counts physical triangles, not points or grid flags.

**Original catalogue.** Use the [two-family incidence catalogue and its G≤62 versus G=63 split](https://github.com/mxym/math/commit/0e8998c671b3b70be7f2ce0d62c54c917987f5ea). Give each point k times its number of incident triangle-lines of degree ≥4, and each grid minus three times the sum of its six degrees. The total cost is 3(kH−K). The same universal exclusions and degree-six bound are used, and the endpoint rows are confined to G=63. The vacuous −K≤0 is included. Each of sixteen certificates gives an integer price on the 24,594 surviving columns. If the least per-column residual is negative the verifier subtracts its worst possible contribution, using at most 99+G+2·231+6G actual objects (replace G by 62 on the lower range), as in the [fixed-G proof](https://github.com/mxym/math/commit/5b21a235864fcea1bce54e28f1cfc620ce330585). Division by three and integrality of K−kH give the table.

**Rank-38 application beyond the all-grid face.** Let B=P−6G count bad prisms and g the directed positive-charge 121 fields. A true graph edge e belongs to just one triangle T. Let b(e) count prisms on e as a rung. This is the number of common pairs in two perfect matchings of twelve labels; thus b(e)≤6 and cannot equal five. Each grid through T completes one such prism. Also d(T)=5 is impossible by the old six-tip complement argument. On a double-121 edge, the six-completed case b=d=6 is [excluded](https://github.com/mxym/math/commit/5cf8126d1237d4626281d1f4c63015fa9b8f6ce6). Once the four-completed obstruction b=d=4 is imposed, every double-121 edge on a triangle of degree at least four must instead have b=6,d=4, so it uses two actual bad prism incidences. Each bad prism can appear on at most its three rung edges. Since at most 1386−g/2 edges are non-double, we have
```
g + 6H ≤ 2772 + 3B .
```
On the fourth entry, B≤2I+min(2E,J₁) by the [339 classes](https://github.com/mxym/math/commit/3a7cc610e9915464df20788277c65af3c566cb40): each independent-positive unit 339 pays ≤2 bad prisms, and the rest are single images coming from the two covers of a nongrid square. Such squares inject into the E edge-positive native 123 fields. Do not count bad prisms as a supply of additional grids. These are necessary conditions, not an exclusion of the whole fourth entry.

Run `python -IB verify.py` in the checkout, or supply the pinned original `conway99-six-v1.tar.gz` as the single argument. The grid certificates do not depend on floating-point arithmetic or on the 121 obstruction.
