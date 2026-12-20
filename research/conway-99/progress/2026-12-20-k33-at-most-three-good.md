# At most three good prisms in an antiparallel six-fiber K₃,₃ core

Zhang, Yongxian · 2026-12-20

In a hypothetical SRG(99,14,1,2), fix two shores of three triangular fibers each. The triangles in one shore are pairwise anticomplete; every one of the nine opposite pairs forms a prism (three cross matching edges). Call a prism good if it is contained in an induced 3×3 rook grid. Then **at most three** of the nine prisms are good.

The [five-good exclusion](./2026-12-20-k33-four-good-compatibility/) and the earlier forbidden eight-, nine-, and ten-fiber diagrams leave 117 marked four-good masks, in four orbits under permuting rows, permuting columns and exchanging the shores. Their least numeric representatives are 15, 27, 29, and 85 (orbit sizes 36, 9, 36, 36). The remaining abstract orbit, with representative 78, was already excluded by those forbidden diagrams. The [old exact search](./2026-12-20-k33-four-good-compatibility/) closes 27, 29, 85 using a shared symmetric exterior assignment. For 15, the [integer proof for the nonaffine bases](https://github.com/mxym/math/commit/0976d9ea9615a413ffa2af9b6ed73fbe05746af3) and the [nine affine chart certificates](./2026-12-20-k33-affine-terminal-complete/) close the final orbit. These are ordered diagrams quotiented by allowable relabeling, not assumed automorphisms of the putative graph. The conclusion concerns this six-fiber core, not an arbitrary good rectangle or all configurations in a Conway graph.

## Counting consequence

Let X count these six-fiber cores without orientation, B count all bad prisms, and t_A count the prism partners of fiber A. The [common-mates bound](https://github.com/mxym/math/commit/2a08319db2dcec719fabbe537e27e539e27a71f9) gives at most three common mates for two antiparallel triangles. Accordingly a specified same-shore pair determines at most one such core: its three opposite triangles must be the three common mates, and two opposite triangles determine the original three similarly. Cores containing a fixed bad prism AB therefore use disjoint pairs of the other prism mates of A, and likewise of B. Each core contains at least six bad prisms, giving
```
6X ≤ Σ_{AB bad} floor((min(t_A,t_B)−1)/2) ≤ 5B ,
```
where the last bound uses t_A,t_B≤12. No positive lower bound on X or existence of the whole graph is claimed.
