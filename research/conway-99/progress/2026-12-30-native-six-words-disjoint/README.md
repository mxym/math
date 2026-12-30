# Distinct native Hoffman six-word dependencies have disjoint supports

Zhang, Yongxian

**Rank-38 theorem, all palettes.** No two distinct binary words of weight six on the indicators of distinct original-native Hoffman 22-cocliques share a label. Thus every native 22-set participates in at most one six-word. In a family of J such sets the number of six-words is at most floor(J/6). This is a constraint on the supports of **binary dependencies**, not a statement that the cocliques of two words have disjoint physical point sets.

Distinct six-words meet in at most two labels by the [six-word relation and overlap theorem](https://github.com/mxym/math/commit/33a99297623a0fc3f014ef581764c8a8b46b18d6). The [two-dimensional native code atlas](https://github.com/mxym/math/commit/f37ea2c7d2990b5cb90201640187797fc3862f9e) excluded intersection one and, for intersection two, gave exactly one necessary labeled singleton graph on the ten participating sets. Its three color classes have sizes 2,4,4. The two overlapping six-words have sum of weight eight. The integer graph encoding in that atlas, 17938372445300, uses the bit i+j(j−1)/2 for i<j. The following independent, rank-free physical exclusion of this last graph completes the proof.

**Ten-set physical theorem.** No (99,14,1,2) graph admits ten 22-cocliques indexed 0 through 9 which meet in one on the following row lists and in eight on all other distinct pairs:
~~~
0: 4 5 8 9       1: 2 3 6 7
2: 1 3 9         3: 1 2 8
4: 0 5 7         5: 0 4 6
6: 1 5 7         7: 1 4 6
8: 0 3 9         9: 0 2 8
~~~
This geometric statement uses neither original-nativity nor total native span, nor any assumptions about other sets or marker types.

**Counts, all on original physical points.** We use the [integer census and projected-edge method](https://github.com/mxym/math/commit/ae1e5a7b24643e8ad37478e7528b2ee317517e93) with the displayed ten sets directly; there is no assumption of two further sets completing a cube. For reproducibility the certificate reconstructs the full method rather than importing an already-excluded twelve-set domain.

1. For H with diagonal 22 and off-diagonal −5/4, test all 1,024 station marks b by requiring that the vector of inner products 9b−2 is consistent with the kernel of H and has projected squared norm e_b≤28. There are 104. At most floor(27/(e_b−1)) stations have a common mark if e_b>1. Use actual triple bounds (three eight-intersections have triple size 3 or 4 by the [rank-free triple theorem](../../unpublished-neighbor-sieve/shared-norm-18/hoffman-triple-eight.md); otherwise at most one), plus exact lower marginals, to tighten bounds. Conditioning on a single purported root of a named mark and checking every compatible neighbor/nonneighbor class excludes 54 marks by 480 integer multiplier terms. These are new rooted prices, with the old nine-word verifier reused only for its arbitrary-size arithmetic routines.
2. The sixteen singleton pairs must be covered exactly once by the marks containing pairs. Branching on the first uncovered pair gives 70 exact covers. With the chosen marks' counts fixed to zero or one, 22 unknown populations remain; the exact mass, set-size and pair equations have rank 21 in those populations. On an invertible 21-row/column minor the inverse is integral. The last count is tried at every integer in [0,99], then all original equations and counts are tested. There are 368 nonnegative integer populations, of which 52 satisfy all physical triple bounds. This is a necessary domain, not a construction.
3. For each population q use integer variables E_ij=E_ji for actual edges between classes, with diagonal entry twice the internal edge count. Total ordered edge count is 1,386. Class degrees are 14q_i and adjacency to each named coclique totals 0 or 4q_i. The projected Schur norm on also conditioning on a fixed station of class i bounds neighbors **and** nonneighbors of each class j, with its own root excluded and both endpoint bounds imposed. For integer class weights s put a=Σq_i s_i, b=Σq_i s_i², and P the projected squared norm of the weighted sum of station vectors on the named span. Projecting the PSD 27I+J−9A off that span and using the complementary PSD 44I−2J+11A yields
~~~
  9 Σ_ij s_i s_j E_ij ≤ 27b + a² − P,
−11 Σ_ij s_i s_j E_ij ≤ 44b − 2a².
~~~
The sums are ordered, not upper triangular sums. Integer coefficients can be divided by their gcd rounding the right side down. Across the 52 cases the checker reconstructs 1,619 such direction rows, and checks that each final price has **nonnegative multipliers**, nonnegative coefficient on every single edge variable, and strictly negative right side. All 52 contradictions use 11,352 terms total, with smallest strict gap 11,931.

**Replay.** `python3 -IBu verify.py /path/to/nine-word-verifier` with the directory containing the standard-library verifier from [105f4646](https://github.com/mxym/math/commit/105f4646e4b2f9e15f5e52b761db3660bc453499). Keep all four certificate parts beside this file. No numerical optimizer, floating-point arithmetic or solver is needed.

