# A Hoffman 22-coclique has ternary block defect at most two

Zhang, Yongxian

Let C be any physical Hoffman coclique of cardinality 22 in a hypothetical strongly regular graph with parameters (99,14,1,2). With B the incidence matrix between C and its 77 exterior vertices, put h=dim ker(B^T mod 3). Then **h≤2**. In fact the proof only needs a 2-(22,4,2) block design in which no two distinct blocks share three points. This includes nonnative C, arbitrary rank and arbitrary palette. In the exterior projector theorem [here](../2026-12-30-hoffman-exterior-tight-frame/README.md) and [the ternary rank identity](../2026-12-30-hoffman-ternary-block-rank/README.md) this gives
~~~
rank₃ L ∈ {17,19,21}.
At rank 38: det E_C = 3^(21−2h) 7^r, h∈{0,1,2},
r=16 for native C and 18 otherwise.
~~~
No actual graph, C or attainment is asserted. In particular this alone does not exclude a single native C.

**Reduction of five word types to three.** Use the preceding ternary rank note's word argument: BBᵀ=12I+2J, block-complementation on pairs and the number of blocks through a signed site give, up to negation, five nonzero compositions (pluses,minuses)=(6,6),(9,9),(0,15),(3,12),(6,9). Among the five possible ternary-zero block profiles (p,m)=(0,0),(0,3),(1,1),(2,2),(3,0), let the counts be X. Count all blocks, plus/negative incidences, ++,+−,−− pairs. The six right sides are 77,14a,14b,a(a−1),2ab,b(b−1) where a,b are word counts; the six left coefficients are respectively 1,p,m,binom(p,2),pm,binom(m,2). These equations have a unique solution for every type:
~~~
(6,6)   7  8 48  6  8
(9,9)  −1 12 18 36 12
(0,15)  7 70  0  0  0
(3,12)  3 40 24 12 −2
(6,9)   1 18 36 18  4
~~~
The two negative cases are impossible. There is at most one antipodal pair of monosign weight-15 words in the *whole* code: for its complement U of size seven, the blocks lying wholly in U form a set of seven, all other blocks meet U once. Associate the vector +U and minus its seven contained blocks. For two such sets U,V the pairing is 7(t−1)/3, t=|U∩V|, by BBᵀ=12I+2J. For different choices t=1 or 4 (it is nonnegative and at least t). At t=1 this lower bound already fails, and t=4 would require three different blocks inside the four-site intersection.

A quick separate check already excludes a four-dimensional subcode without using the one-monosign bound. In the complete dual word multiplicity with three pluses and four minuses, the zero word of the primal contributes binom(22,3)binom(19,4). The paired character contributions for the three surviving types are −1860,30135,1866, all 3 modulo 81 (coefficient extraction is replayed). Adding 40 pairs gives remainder 27 modulo 81, impossible.

**All three-dimensional subcodes.** Choose a basis. On the 22 named sites its columns have labels in the 27 vectors of F₃³. For each of the 13 projective linear forms, the counts for coordinate values (0,1,2) are one of (10,6,6),(7,6,9),(7,9,6); at most one may instead be monosign. If the latter exists, change basis and sign so that the first linear form has counts (7,0,15). Enumerate all 3^13 or 3^12 assignments respectively. For label v, sum over the 13 forms the count for the value of that form at v. Each equal label contributes 13; every distinct one contributes four (the corresponding perpendicular plane has four projective points). The sum therefore equals 88+9n_v. Recover all frequencies n_v and reject negative or nonintegral ones, an exact necessary test. A recovered multiset specifies the full column labelling up to permuting the named sites. Applying all 11232 invertible linear maps on the three-dimensional label space, grouping only when the destination is in the enumerated list, yields:
~~~
no monosign:   1594323 assignments → 18954 frequency lists → orbit sizes 5616,5616,5616,702,1404;
one normalized monosign: 531441 assignments → 486 frequency lists → orbit portions 216,216,54.
~~~
The second row counts members of each orbit lying inside the normalization, not the size of the whole unrestricted orbit. All maps preserve the zero-sum blocks; no orientation hypothesis about the graph or any other field enters.

**Physical block test.** For each representative give its 22 sites fixed indices, repeating a label according to n_v. List *all* 4-subsets of distinct sites whose four labels sum to zero. Such a block can appear at most once. Let x_B be its zero/one indicator. Every pair occurs twice; every triple at most once. With A the pair-vs-block incidence and T the triple-vs-block incidence (rows with at most one column are unnecessary), A x=2 and T x≤1. This is only a necessary model. It is infeasible for all eight representatives. The first one needs 93 binary splits/94 leaves, the third one needs 1 split/2 leaves, and each remaining representative has a direct linear contradiction. A split fixes one previously unfixed physical 4-subset, taking *both* values. At a leaf exact integer row multipliers y and z (z≥0) satisfy
~~~
2 sum y − sum z > max_{remaining independent binary choices} (Aᵀy−Tᵀz)·x.
~~~
The right side is the exact sum of the positive free coefficients and the forced contributions, not an optimizer or approximate dual. Across 102 leaves the minimum strict gap is one. Thus no three-dimensional subcode exists. No exhaustive assertion about an actual 99-site graph or about the remaining h≤2 is needed.

**Independent replay.** Run `python3 -IB verify.py` with Python's standard library and a C++17 compiler. It derives the two impossible types and four-dimensional integrality check, recompiles `enumerate.cpp` in a temporary directory and byte-checks the complete recovered orbits against `orbits.txt`, regenerates every allowable block/pair/triple, then checks the entire binary tree and each strict price in `trees.gz.b64`. There is no unverified floating-point constraint, optimizer dependency, or imported classification.
