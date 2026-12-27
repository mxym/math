# Full negative-to-positive census at a two-edge receiver

Zhang, Yongxian

Continue the [tight-source reflection matching](all-tight-middle.md), with its hypotheses (rank 38, fourth branch, genuine 125 and no genuine 230, 228 optional). This is a constraint on overlap of actual incoming tight sources, not an exclusion of the entire branch.

At a tight source `Y` with native pivot `e`, write `Z=R_e(Y)`. When Z has two native positive edges, call the other one `f`. Its 18 actual negative stations define 18 physically indexed subsets of its seven actual positive stations. Keep the complete multiset of these subsets, not just an intersection-size or clean-key census. Canonicalize by simultaneously relabelling the two ends of e, the two ends of f, and the three positive singletons. No assumptions are made about any further automorphism. Generate both oriented canonical multisets, one with e first and one with f first. If another tight source contributes to the same Z then its pivot must be f by the involution. It must therefore supply the reversed canonical multiset. Conversely, matching multisets need not be realizable.

The [complete actual source atlas](all-tight-atlas.md) already excludes 49 mothers. Replaying every remaining root whose receiver has two positive edges gives **129** root types. For **32** of these, *every* one of the candidate multisets lacks a reverse partner. Any such arrow is private globally among tight sources, even if the recipient is loose, and even if the second source would have been of a different tight type. In particular the two arrows of bottom type 211 each have 18 candidate multisets; none admits a partner. The first six-by-six restriction alone admitted 79 formal donor roots at each of the 101 and 160 pivots; this does not assert that any of those share.

**Original-key payment.** At the private arrows, the entire true residual `c(Z)−2−λδ(Z)` may be allocated to the unique tight incoming source instead of half. In particular each of the two arrows from type 211 has residual at least two for λ=1 or 11/12. They each retain two full units in the new population inequality. Keeping the eight one-edge types and the exceptional X as in the [matching theorem](all-tight-middle.md) gives simultaneously
```
W ≥ (11/12)Δ + T₂ + B + T₁[8] + 2B₂₁₁,
W ≥ Δ + T₂ + B + T₁[8] − X + 2B₂₁₁,      2X ≤ J₁₂₈ ≤ M₁₂.
```
These do not add wholesale to the separate prior `Δ+4B` inequality: some receivers of other types could still overlap. More generally each certified private arrow can use its full residual whenever it had been billed at half. An arbitrary rooted pair whose spectrum survives is not a charged collision.

**Replay** with the same hashed first-atlas JSON and the 371-board generator as the matching theorem:
```sh
node tight-decks.cjs | python3 -IB all-tight-receiver-spectrum.py /tmp/conway125-atlas.txt
```
The verifier regenerates all source footprints without external packages. For each live two-edge root it also verifies the passport pairs (h,c) exactly agree with the earlier ledger before computing the reverse-signature dictionary.