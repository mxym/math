# The six regular-rank-33 charts have exactly one ordinary harmonic relation

Zhang, Yongxian.

Assume rank 38 over F7 for the Gram G=3I−A+4J of SRG(99,14,1,2). In the connected doubly mate-aligned triangle catalogue, the six specified terminal inputs with principal rank 33 all have **true old rank 35** if they extend. This fixes the span of the 39 old physical labels; it does not exclude the six charts, and does not require the global graph to have an automorphism. The normalized near matchings and pi arrays are written separately in each JSON; see the [30_21 proof](../2026-12-20-rank38-double-aligned-endpoint-30-21/README.md) for the input orientation and elementary single-ray tests.

## Argument

Let S be the three roots and the 36 near points. Remove three universal root-star relations (the columns of 3I−A of the roots) from any global relation on S, by zeroing its three shore sums. The far rows give C^t h constant, hence zero by summing (60 mod 7 ≠0; each near site sees 10 far points). Then the root entries vanish by the root equations. Thus the remaining ordinary global dependencies are precisely h in the space H of blockwise-neutral harmonic vectors on the near cubic graph satisfying C^t h=0. We have dim H=3 in all six inputs; this nullity is checked, not assumed from the input name. If z is that actual relation-space dimension, the true rank of S is 36−z.

The regular 33-dimensional block can be split off inside the nondegenerate 38-space. In its five-dimensional orthogonal complement the image of the old nullspace is totally isotropic of dimension at most two. Consequently true rank is at most 35: z≥1. To show it is at least 35 we exclude z≥2. Any two-dimensional subspace of H corresponds to a projective line, containing exactly eight of the 57 projective directions. The proof has to hit **each such line**, not just one arbitrary basis. It suffices to rule out one of its rays or test its two equations simultaneously. No line or ray quotient by an old or global symmetry is needed.

The row and price tests for individual directions are exactly those in the companion note: a nonnegative integer congruence score with a negative required total, forced minima in the 60 unordered pairs of a whole shore, or grouped residue prices contradicting the exact physical pair targets D=(12I+2J−A_S−A_S²)[near,near]. We retained only the indicated subset of single-ray certificates required to hit the lines. The line enumeration is regenerated from the input three harmonic basis vectors; it does not use supplied orbit counts.

| terminal | discriminant representative on the chosen old pivot | retained single-ray certificates | lines left for joint check (of 57) |
|:--|--:|--:|--:|
|33_7|3|14|0|
|23_12|1|15|1|
|23_2|3|14|0|
|23_5|3|11|4|
|40_19|6|13|0|
|38_13|5|8|0|

Five lines require a two-equation test. On such a line choose independent h,k. Enumerate **all physical six-contact words** surviving old common-neighbor upper limits and both charges h·w=k·w=0. Assign integer prices to individual physical old pairs, including the diagonal. The total price of sixty actual words is fixed by D. No physical word may occur twice (it would supply six common neighbors). Therefore the sum of the positive prices of every candidate word is an upper bound, even if words with conflicting geometry are simultaneously counted. The exact results:
```
terminal    words    required    upper
23_12        1588      1452       410
23_5         1752       286       264
23_5         1752       282       266
23_5         1752       276       231
23_5         1752       274       205
```
Every line is excluded, so z=1. Equivalently, modulo the unique kernel direction the images of two independent harmonic marks form a genuine totally isotropic plane; their coordinates may not be deleted or compressed to a single mark. The true far rank 36 in this bank from the earlier theorem remains a different result.

## Verify

Python 3.8+ standard library only. From this directory:

    for f in input-*.json; do python3 check.py "$f" || exit 1; done

The program computes principal rank and discriminant, checks all harmonic vectors, regenerates all 342 candidate projective lines, and replays the integer single- and double-charge weights. No optimizer, numerical rank calculation or unverified receipt is needed.
