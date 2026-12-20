# No three parallel six-grid roots: closing the (4,4,4) edge-rank branch

Zhang, Yongxian. In a hypothetical strongly regular graph (99,14,1,2), let h be the number of triangles contained in six complete rook grids. The [earlier three-root reduction](../2026-12-20-three-single-mark-exclusion/README.md) gave h≤3 and showed that three such triangles, if present, are precisely the parallel lines of one 3×3 rook grid. This paper excludes the last local rank pattern of that parallel case. **Together with the separately verified lower and mixed edge-rank branches, h≤2.** The 99-graph is not thereby excluded.

## Inputs and known branches

The three exterior groups each consist of five six-site prisms. Every two prisms in different groups are coupled by a perfect matching. A stripe is a two-site vertical color pair. The integer 15×15 table N_AB records physical matching edge counts stripe-to-stripe between groups A,B; its binary reduction is the incidence parity. Previous notes show the common joint binary rank q≤4, the three-group stripe Gram has rank 2q, and both ranks zero through two of a single edge have been excluded. The [q=3](../2026-12-20-parallel-root-no-rank-three/README.md) and [all-three-rank-three](../2026-12-20-parallel-root-rank-four-no-three-rank-three-edges/README.md) arrangements have been excluded separately, as have the [q=4 mixtures (3,3,4),(3,4,4)](../2026-12-20-parallel-root-mixed-rank-exclusion/README.md). We exclude three edge ranks four below. The 1,948 concrete tables from the rank-four pair census are the inputs; they overcount feasible physical matchings.

## Aligning three independently normalized edges

Each end of each rank-four edge is a full-rank 5×3 array of vector labels u(a,h)∈F₂⁴, in the input edge's coordinates, and its physical parity equals u·v. Undo the pair census's global color quotient by enumerating all six **simultaneous** permutations of its physical hues, not separate hues at the two ends. Then independently enumerate all 120 prism permutations at each endpoint. For each such five-prism order, take the 4×8 binary coefficient matrix of the four coordinate functionals on the first four prisms and the first two hues. Its row space determines the full 5×3 group in the common physical colors (the other entries are prescribed XORs). Choose a canonical group by the least reduced-row-echelon code over prism permutations, retaining every order attaining it. If the canonical echelon pivots are p₁,…,p₄, their columns in the canonical group form the coordinate unit vectors; their **original** four-bit site labels therefore give the correct change-of-basis witnesses without guessing orientations. For any aligned pair, record the binary map whose ij entry is the dot product of the original labels at the two endpoints' canonical pivots i,j. Record also the actual unsigned N in that very same prism and hue order. Allow presenting the table at either end, transposing on reversal. Multiple concrete tables and multiple gauges with the same binary map are all retained and deduplicated only when literally identical.

Restoring the gauges of the 1,948 inputs gives 1,197 occupied fixed-hue group shapes, 7,577 oriented shape pairs and 24,204 possible aligned binary maps. The endpoint shape codes refer to group labels, not graph invariants. For a triple of shapes a≤b≤c (equal shapes are allowed, as are repeated tables), write M,N,L for maps AB,AC,BC. Each is invertible. The full stripe Gram is of rank eight iff the 12×12 matrix with these off-diagonal blocks and their transposes, and zero diagonal blocks, has rank eight. Since the first eight coordinates of the A,B block are nonsingular, this is equivalently the symmetry of Lᵀ M⁻¹ N. A direct unreduced check gives 142,459 aligned map tuples on 1,788 shape triples. As a runtime reduction the replay takes representatives of the first edge AB under the independent endpoint prism stabilizers of a,b, then of edge AC under the still-free c stabilizer. It leaves every BC map available. This never assumes the completed graph admits any symmetry: after selecting representative map labels it still enumerates every compatible concrete N on all three edges. Among 59,828 resulting map trials, 5,467 pass the rank test, representing the same 1,788 shape triples.

## Real compression and actual site-parity check

For each remaining aligned map tuple join the three complete unsigned edge lists. This gives 29,943 triples, counting this chart's representatives rather than graph isomorphism classes. In each group take an integral 15×8 basis C=([I4;−1 −1 −1 −1] tensor [I2;−1 −1]) for the vectors with sums zero within each prism and within each hue; use unit-normalized even pair-sums for the 15 coordinates. The diagonal prism adjacency J3 vanishes there, and all these vectors are perpendicular to the global constant vector. Set G=diag(CᵀC,CᵀC,CᵀC), and Q with zero diagonal and off-diagonal CᵀN_AB C, CᵀN_AC C, CᵀN_BC C, and the transposed reverse blocks. Then 6G−Q and 8G+Q must be positive semidefinite, since the full adjacency has real eigenvalues in [−4,3] on the nonconstant space, and the even matching block is N/2. Only four triples survive; for every rejection, the replay confirms a proposed negative quadratic form with an integer vector or certifies an exact negative inertia by integer congruence. A numerical eigenvalue alone never excludes a candidate. All four also pass the preceding necessary linear parity equations on assignments of the two physical sites in a split stripe.

## A short integer contradiction for each remaining triple

Use only the middle group B. Fix one of its 15 stripes. If its two physical sites induce 15-vectors p,q of first endpoint colors in A, and r,s of last endpoint colors in C, its true two-step contribution A to C is prᵀ+qsᵀ, with both endpoints using the **same physical mid-site order**. The identity
2(prᵀ+qsᵀ)=(p+q)(r+s)ᵀ+(p−q)(r−s)ᵀ
shows precisely what has to be supplied by the odd sites. Write the two differences d,e. Over all middle stripes the known sum of the first products is N_AB N_BC. The number of two-step paths through these middle prisms, after aggregating physical stripes on the outer endpoints, must be 4J−N_AC by the SRG identity (within either endpoint's own prism each site has one neighbor of every hue, so the two within-end contributions each subtract 2J from 8J). Consequently:
```
sum over 15 middle stripes of d e^T = T := 8J − 2N_AC − N_AB N_BC.
```
For a specified middle stripe b and source prism, the column of N_AB prescribes the two source colors with multiplicities. Choosing the two endpoint orders produces all possible differences d, and each of its three global hue sums must vanish because the two physical sites have the same 1/2/2 quota. Generate e similarly from N_BC^T. Allow every pair of these choices; this may ignore joint realizability but cannot remove any true completion.

For an integer 15×15 weight W, every admissible T must satisfy
```
<W,T> ≤ sum_b max_{admissible d,e at b} d^T W e.
```
The following four witnesses already contradict it. Each list entry is (zero-based source stripe, zero-based target stripe, signed weight); unlisted entries are zero. Use the physical matrices in the companion certificate, in its stated order AB,AC,BC.

|Case|Nonzero entries of W|Required|Available maximum|
|---|---|---:|---:|
|1|(12,2,−1), (13,1,1)|8|0|
|2|(13,10,1), (14,9,−1)|8|0|
|3|(13,6,−1), (14,8,1)|8|0|
|4|weight −1 at (3,12),(4,7),(5,5),(6,5),(6,6),(8,14),(13,5),(13,6),(13,13)|27|9|

Thus not even a single middle group can supply the exact physical-color two-step counts in any case. The four terminal contradictions require neither a floating solver nor a large backtracking tree.

## Reproduction

* The [pair-census proof and exporter](../2026-12-20-parallel-root-mixed-rank-exclusion/rank-four-pair-census.md) generate the complete table input. The [consolidated JSON array](../2026-12-20-parallel-root-mixed-rank-exclusion/rank-four-color-tables.json) has the same 1,948 entries and can be passed as a single file.
* Run `python3 all-rank-four-replay.py ../2026-12-20-parallel-root-mixed-rank-exclusion/rank-four-color-tables.json` with those five JSON arrays. Expected counts: 59,828 / 5,467 / 1,788; 29,943 / 4 / 4. Its final exact 15-column physical search reports False through all three middle groups on all four retained tables.
* Independently, `python3 last-four-certificates.py` needs only the standard library, carries all four 675-byte physical input records, and returns `1 8 0`, `2 8 0`, `3 8 0`, `4 27 9`. These weights are checked via direct physical destination-slot orders, not by the large search engine. A separate JSON gives the canonical shape/map keys and the same zlib/base64 matrices.
