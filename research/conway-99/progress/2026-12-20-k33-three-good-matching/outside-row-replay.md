# Exact outside-neighbor row rejection for 22 three-good matching charts

Zhang, Yongxian · 2026-12-20

Continue the [three-good matching margins](./README.md). The initial 21 gauges and 756 cap diagrams are not all distinct under residual relabeling; preserve the six original triangle fibers as two shores, permit swapping shores, and preserve exactly the three marked crosses. Once the permutations of the two shores and one physical three-site fiber are fixed, all remaining physical labels are propagated through their unique cross matches; compare full 27-by-27 adjacency after the label permutation. This maps the 756 to 260 classes and the 170 nonempty-margin charts to 60 classes. This uses only marked isomorphisms, not an assumed automorphism of any completion.

The 22 classes with at most 120 full contact tables have the following [base, surviving cap orientation, number of 72-row contact tables, passes outside pair-row tests]:

[[1,106,27,0],[3,21,81,0],[5,62,2,0],[5,69,40,0],[5,135,4,0],[6,62,44,0],[6,69,49,0],[6,135,18,0],[6,168,60,0],[7,106,32,0],[7,140,64,0],[9,28,9,0],[9,106,8,0],[10,7,8,0],[10,52,48,0],[12,166,32,0],[13,7,36,0],[15,52,60,0],[15,59,18,0],[16,161,81,0],[18,7,100,0],[19,59,21,0]]

The 842 tables have zero passes. The original 170-chart convention counts 58 orientations in these 22 classes, so at most 112 of those 170 remain. Extra chart-level or barycentric equivalences need not be used. No global graph exclusion or limit on the number of all good prisms beyond the six-fiber theorem is concluded here.

For each fixed 72-row table C over W, an actual exterior row at x is an 11-subset of the other rows with old-column sum the exact 27-vector 2 minus C_x(I+W). Generate the three pieces in layers separately: for each cap-site color its neighbor count is already fixed, and every candidate y must be compatible with x in both directions, including not sharing two known sites with x. Do not include two neighbors of x that already have two common old sites. Such pairs automatically belong to a single layer. Sum the three possible old S/T coordinate-count vectors; nibble packing is exact because each total coordinate is at most eleven. Retain all full row masks matching the prescribed sum. An empty row discards the table. For distinct rows x,y, retained masks a,b have to agree on a_y=b_x, and satisfy |a intersect b| = 2 - |C_x intersect C_y| - a_y. Repeatedly discard mask a at x if no remaining mask b at y can support it. Skipping an expensive pairwise support test only weakens the rejection. A witness for a full 99-graph has a valid row at every vertex and survives each iteration. These replays stop only on an empty domain for all the listed tables; no SAT-status or floating eigenvalue is required.

The supplied three-source files are the margin counter, the geometric chart-isomorphism census and the row-domain replayer. NumPy is required for chart construction. Run the census with `python3 chart-orbits.py 84`; to reproduce all 22 rejections use the space-separated base/orientation pairs below in one invocation or split them as desired:

```
OPENBLAS_NUM_THREADS=1 python3 row-replay.py 84 1 106 3 21 5 62 5 69 5 135 6 62 6 69 6 135 6 168 7 106 7 140 9 28 9 106 10 7 10 52 12 166 13 7 15 52 15 59 16 161 18 7 19 59
```
