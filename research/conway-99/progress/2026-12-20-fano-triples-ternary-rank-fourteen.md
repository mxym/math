# Every 2-(15,3,2) design has ternary incidence rank 14

Research progress, 2026-12-20. Zhang, Yongxian.

**Lemma.** The point-by-block incidence matrix T of any 2-(15,3,2) design has rank 14 over F₃. In particular this applies to the 15×70 triple matrix of a norm-14 Fano field, including when its binary rank is 15. No assumption on a Baker split, any graph automorphism, or the rank of the full graph enters the proof.

**Proof.** The constant point vector lies in the left kernel because each block has size three. Any other kernel vector colors the points by their three F₃ values. A zero-sum block is either monochromatic or has one point of each color. If at least two colors occur, a pair of unlike colors belongs to a block and forces the third color. Fix one point of a given color. Every block containing that point and a point of a second color must also contain one point of the third color. Since every pair appears precisely twice, counting those blocks via the second or third color shows that these two color classes have the same size. Do this from each color. The three class sizes are therefore all five. Within a class its ten pairs each belong to two blocks, all wholly in that class. Every such block accounts for three pair incidences, but 20 is not divisible by 3. The contradiction leaves only the constant left kernel, proving the rank claim.

This does not exclude the binary-rank-15 Fano case. It supplies the ternary kernel dimension there without appealing to the local 7/8 decomposition.
