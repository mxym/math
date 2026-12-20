# Excluding three nondegenerate hue groups in the three-parallel-root case

Research progress, 2026-12-20. Zhang, Yongxian.

Conditional on three parallel six-prism triangles in a single rook grid, there are three exterior groups of five six-site prisms each. Define a group's 15 stripe rows by summing the matching edge incidences between its three named vertical pairs per prism and the 30 vertical pairs in the other two groups, modulo two. A group is **nondegenerate** if these rows are distinct and nonzero. No such configuration can have all three groups nondegenerate. This excludes only that subcase.

## Inputs

Use the [binary-rank quotient and pair census](../2026-12-20-parallel-root-binary-pair-sieve/README.md). Nondegenerate groups admit the same three-color coordinates, with the global grid hues held in the order 0,1,2: the five triples of row vectors (decimal numbers for binary vectors) are (1,12,13),(2,7,5),(4,14,10),(8,3,11),(15,6,9). For two groups every binary coupling has the form dot(F(x),y) where the 16-bit encoding of F lists F(1),F(2),F(4),F(8) as four-bit digits, lowest digit first. The previously established unsigned five-prism quota check leaves the 46 matrices hard-coded in the replay; it is important that this is an input result (not assumed sparsity). A triple is stored in the order AB,AC,BC. Each horizontal concatenation of two coupling matrices must have rank 4, and the symmetric 12-by-12 three-group Gram must have rank 8, by the joint rank theorem. There are 10,200 such triples.

Abbreviate by N[a,b](s,t) the number of actual matching edges between physical color s in prism a and physical color t in prism b. Each block has margins 2. In the 45 nonzero group codes above every nonzero local parity block is a 6-cycle incidence matrix, uniquely giving N (six ones). The remaining zero parity cells are 2 times permutation matrices. When the group code has rank 4 they are a matching on the five prism labels. When rank 2 they are one row and one column. Hence in either case a zero cell which is the only unknown in its row or column is determined entrywise by subtraction from the aggregate color quota 2 on the diagonal and 4 elsewhere. Repetition determines all cells, including the central cell of that row/column. The replay reconstructs these N's and checks they are 2 times permutations for all 45 codes. Rank-zero group codes need not be reconstructed; they are independently impossible by the 30-point quotient norm proof.

## Orbit reduction

Gauge generators: cyclically shift the five prism labels in any one group, or reverse their cyclic order there (the colored K5 cycle and complementary cycle are preserved); exchanges of group names are also allowed, transposing a coupling when its orientation reverses. They preserve all input stripe labels as well as the edge, hue, and Gram constraints. Enumerating the triple pool and taking connected components of these explicit generators gives only seven orbits, listed in the accompanying replay. In particular the two nonzero-only types (2,2,4),(2,4,4) each have two orbits. There is no symmetry assumption on a 99-graph here: the operations only rename input coordinates.

## Direct two-step physical-color equations

Suppose a,b are prisms in different groups. For their actual 6-by-6 matching P and local prism adjacency D, the two-step adjacency between them through the five prisms of the third group is 2J−P−DP−PD; there is no common grid neighbor for different row projections. Summing rows and columns into physical color pairs gives **4J−N[a,b]**. Indeed a prism vertex has precisely one neighbor of each of the three hues; each of DP and PD therefore contributes 2J after aggregation, while 2J on the six-site level contributes 8J. For two distinct prisms of the same group the two-step count through both other groups is 2J minus shared grid projection, giving **8J−4I** after aggregation. These are integer equations; the sieve only needs them modulo two.

Fix a middle prism c and one of its hues l. For every remote leaf prism a, list the colors of the two matched physical endpoints in a as (d_a,e_a) in sorted order, with repetitions dictated by the l-th row of N[c,a]. Give the two physical sites of hue l in c a fixed order. When the two leaf hues differ introduce a bit u(c,a,l) saying whether to exchange that order. No bit is needed when the hues are equal. The contribution of the two middle sites to the 3-by-3 paths from a to b when all bits are zero consists of one path at (d_a,d_b) and one at (e_a,e_b), counted with multiplicity. If both lists split, exchanging exactly one order toggles the four cells {d_a,e_a} × {d_b,e_b} modulo two. Thus the correction is this rectangle times (u(c,a,l)+u(c,b,l)); if one or both lists do not split there is no correction. This equation uses only necessary physical-site assignments, with **no invented equality between bits at opposite ends of a matching**.

Also impose the 1/2/2 per-site quotas modulo two: in every middle hue pair its first physical vertex must have one across-group neighbor of its own hue and two of each opposite hue in each of the two neighboring groups. In a given remote prism its contribution is the first-listed hue when u=0 and the second when u=1. Summing gives a linear equation; checking just one physical site of the pair suffices, though not necessary for soundness. The associated affine system is checked by eliminating binary coefficient rows with constant term in their low bit; reaching integer row 1 is the explicit contradiction. If an edge's entire group has zero code and unknown N, any equation using that edge as a middle-to-leaf correspondence is omitted, a deliberate relaxation, not a rejection.

## Reproduction

Run `python3 signed-parity-orbits.py` with Python 3.10 or newer to use orbit representatives. Alternatively run `python3 signed-parity-all.py` to regenerate the unsigned census and test every one of the 9,000 nonzero triples individually, with no orbit quotient. In the direct replay 8,000 fail at the first test (AB through C), and the other 1,000 fail the next test (AC through B). Orbit representatives, labeled sizes, first contradictory equation (fixed solver order, one-based):
* (0,5763,5763): 300, relaxed system consistent.
* (0,5763,9305): 600, relaxed system consistent.
* (0,9305,9305): 300, relaxed system consistent.
* (426,4122,10901): 3,000, contradiction at equation 469.
* (426,5763,6817): 3,000, contradiction at 325.
* (426,5763,25027): 1,500, contradiction at 469.
* (426,9305,17065): 1,500, contradiction at 479.

The first three are ruled out already since a zero group code forces all its 25 matches to preserve every vertical pair. In that case the 60-point outer adjacency preserves the subspace of vectors constant on the pairs, inducing a 30-point quotient with local blocks J3 and cross-group V a 5-by-5 array of 3-by-3 permutations. The ten-dimensional space of color contrasts in each group (sum zero within each prism) is invariant under V and its transpose and killed by J3. There the outer spectrum occurs in plus/minus singular-value pairs, and the only such real eigenvalues in the six-prism far spectrum {8,3,1,−1,−2,−4} are ±1, with zero absent. Hence all ten contrast singular values are 1. On the five-dimensional space of prism constants, V=J5 in orthonormal bases. The squared Frobenius norm of V would be 25+10=35, but its twenty-five permutation blocks give 75. This forbids any whole zero group interaction, even outside the all-nondegenerate subcase.

Together the four affine contradictions and the quotient exclude the seven initial orbits. This does not exclude duplicate or zero stripe rows in any one group, nor resolve the three-parallel case or the 99-graph problem.

