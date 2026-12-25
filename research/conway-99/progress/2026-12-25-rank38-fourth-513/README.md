# The whole no-018/no-unit-026 rank-38 entry: a tighter 337 bracket

Zhang, Yongxian

Assume a hypothetical SRG(99,14,1,2) has native 7-rank 38 and neither a genuine signed-unit 018 nor a genuine signed-unit 026. There is **no further palette, automorphism or local-layout hypothesis**. Nonunit raw 026, genuine 024, 121, 228 and 230, and either presence or absence of native Hoffman fields are allowed.

Let B be the number of actual charge-three 337 fields, counted once with their natural sign. Then

**74,315 ≤ B ≤ 101,996**.

This replaces the whole-entry interval 74,066–106,246 in the [native-042 and 337 ledger](https://github.com/mxym/math/commit/75ed8b68f709dc646eb08c70d1d2dd6f2522b74c): its width drops from 32,180 to 27,681. In particular the upper bound falls by 4,250. These are necessary inequalities on any putative graph, not a contradiction.

Other simultaneous genuine or native inventories on this entire entry:

| Quantity | Necessary range or upper bound |
|---|---|
| Original/native Hoffman fields J=C222 | at most 5 (not all ordinary Hoffman cocliques) |
| Nonstation native 123 fields S=C123−99 | at most 54 |
| Unoriented true 016 lines D=G016/2 | 62 to 667 |
| Unoriented true 020 lines H=G020/2 | at most 6,532 |
| B+5g and B+6g, where g=G121 | respectively at least 88,175 and 89,493 |

The last two inequalities are separate prices, not additive. In particular if the graph additionally lacks genuine 121, **89,493 ≤ B ≤ 101,996**; this further absence is not assumed in the proof of the whole-entry upper bound. These results do not use the special seven-family assumptions 024=228=230=0, S≤1, or J=0.

## Counting and replay

Combine two previously independent sets of graph necessities: the actual/native-042 and genuine-026 restoration ledger cited above, and the [physical colored-neighborhood atlas](../2026-12-21-rank38-colored-neighborhood-fan/README.md) on exactly the stated domain. A site of signed color i in a physical field of charge a has fourteen neighbor colors with weighted sum −4i−2a. Both this signature and its integral single-site translations have to occur in a permitted whole-field histogram. The exact archived orbit material reconstructs **513** whole-field histograms. Its inequalities count ordered one- and two-step colored flags or nonnegative functions of the complete neighbor-color signature; W (extension-average), C (native) and E=W−C are kept separate. In particular the smaller 466- or 369-histogram seven-palette domains are *not* imported.

The [Hoffman–Fano matching](../2026-12-24-unrestricted-hoffman-fano-matching.md) gives G014≤G222: an unoriented Fano pairs two different ordinary Hoffman cocliques and no endpoint can be used again. The [true-edge correction](../2026-12-24-unrestricted-slot-exact-edge-ledger/README.md) gives 238392·atom478−12g as the sum of same-side edge counts over the two orientations of the genuine 026 lines, hence at most 8T for T unoriented true 026 lines. Here it vanishes because T=0; the uncorrected raw atom need not vanish. These two inputs are rank-free.

The proof file contains nine exact rational weighted sums. All active signs, 59 colored-geometry rows and the resulting equalities are replayed in the original 221 coordinates, with rational arithmetic. The two unrounded B prices are 1576280324/21211 and 3040524970193654077412345163436407885203008491/29809984933381571841639585828192252046175. No optimization solver is used in replay.

Use the pinned atlas directory and single-root base checker from the [whole-entry ledger](https://github.com/mxym/math/commit/75ed8b68f709dc646eb08c70d1d2dd6f2522b74c), and the unchanged colored-geometry archive and Python-FLINT installation from the [physical-field replay instructions](https://github.com/mxym/math/commit/55ba05fff7c18ce7806f524a77c922557d2cf0f4). Only the archive's original two-absence code and certificates are used.

```
python -I verify.py ATLAS_DIR BASE_PY GEOMETRY_TAR_GZ FLINT_PY
```
