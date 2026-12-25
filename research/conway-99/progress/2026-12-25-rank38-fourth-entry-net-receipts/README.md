# The whole fourth rank-38 entry: actual 337 inventory and the raw slot surplus

Zhang, Yongxian

Consider a putative SRG(99,14,1,2) of native seven-rank 38 with **no genuine signed-unit 018 and no genuine signed-unit 026**. This is the whole fourth entry; it is not the exceptional exactly-seven-marker palette. In particular genuine 024, 121, 228 and 230 and nonunit raw 026 may occur. Denote by B the number of actual charge-three 337 fields with their natural sign; D=G016/2 counts physical unoriented 016 lines, g=G121 counts 121 fields with their natural sign, J=C222 counts *native* Hoffman fields and S=C123−99 counts nonstation *native* 123 fields.

| Necessary inventory | Whole fourth entry | Extra assumption g=0 |
|---|---:|---:|
| B | 75,649–101,600 | 89,493–101,372 |
| D | 67–627 | 313–517 |
| S | ≤50 | ≤18 |
| J | ≤5 (previous full-entry bound) | ≤1 |
| R−B, original four-family physical slot excess less B | ≥27,890 | ≥41,017 |
| Distinct physical receipts E≤27 + M on the common chosen cross-root basis | ≥53,998 | ≥80,252 |

Also B+5g ≥ 89,435 throughout the whole entry; the earlier B+6g ≥ 89,493 remains valid. The [previous full-entry interval](https://github.com/mxym/math/commit/e476af9916b18cd8645d896b4a091fabde8b7cb3) was 74,315–101,996. These are simultaneous necessary conditions on a graph, not a contradiction or a claim that a graph realizes an endpoint.

## Which slots and receipts?

Use the [original untrimmed ledger and the fixed cross-root basis](../2026-12-24-rank38-mixed-neutral-slope-and-47606.md): R counts excess physical records over occupied positive-root/four-neighbor slots. It is not a surplus after deleting long edges or trimming any slot to a fixed capacity. Every true 337 here has two eligible positive ends (no genuine 026); unoriented 016 has sixteen signed/rooted slots, and no separate true 018 or true 026 records occur. Thus the original occupancy inequality gives R−B ≥ 16D+B−55,440. The checker proves that **this joint linear form itself**, without replacing D and B separately by their minima, is at least 27,890, or 41,017 under g=0.

E≤27 counts distinct actual short baseline pairs used at unanchored slots; M counts distinct actual complementary mixed keys used at anchored slots. These are not counts of formal projections or all available pairs. The cited physical injection gives E≤27+M ≥ 2(R−B)−j on the present entry, where j counts the selected, rooted radius-28 long keys **on that same basis** and j≤1,782. The two claimed integer receipt bounds follow. They strengthen the earlier necessary 47,606; an upper bound below the new demand is still missing.

## Why nonunit 026 is not silently forbidden

In the full entry T=L026−4g is zero: T is the number of actual unoriented signed-unit 026s, and L026 is the raw unoriented inventory. We do **not** set L026 to zero with g free. Independently, let b3 count pairs of physical 016 lines at absolute inner product 3. The [angle-three theorem](../2026-12-22-angle-three-theorem-121-targets-and-orbit42.md) shows the short difference is always a *unit* 026. Thus b3=0 on the entire entry, not just when the raw shelf vanishes. Only in the g=0 column may all raw 026s and their marked incidences be dropped as well.

## Exact reconstruction

Start with the previously certified unrestricted 221-column chart, the single-root checker, and the physical colored-atlas archive from the [preceding full-entry package](https://github.com/mxym/math/commit/e476af9916b18cd8645d896b4a091fabde8b7cb3). Reconstruct the complete 513 signed whole-field histograms. For the separate g=0 column re-evaluate the same enumeration allowing all types except 018,026,121: it returns 489 histograms, not the exactly-seven-palette domain. Keep the ordinary W, native C and difference E=W−C sectors separate.

For each supporting one-field inequality the verifier reconstructs neighbor/far site signatures on **every** applicable histogram and translates their constant, linear and quadratic statistics back to the original atlas atoms. Integer weights on site kinds and edge-triangle kinds satisfy the degree, color-balance, two-step, triangle, and per-root matching constraints from the [whole-field](https://github.com/mxym/math/commit/55f1113625d4ef020ae7369ead223f7705954c4e) and [local matching](https://github.com/mxym/math/commit/b48b1e0a62e52e51afec9210b064d633a87d9b57) matrix builders. Only their generic matrix builders are reused; **no** histogram filtered using seven-palette absences is imported. Every bounded row includes the worst support-box cost of its signed residual, with site counts at most the color population and triangle counts at most 231. Every rejected histogram instead requires its own strict infeasibility certificate. Different branches cannot spend the same conditional 121-absence row.

Finally combine equalities with rational multipliers and inequalities with positive rational multipliers. Reconstruct each of fourteen claimed bounds in all 221 original coordinates, and round the exact objective only using integrality of the stated count. The full-entry lower prices for B and 16D+B−55,440 are respectively 952157785396/12586667 and 230294060976/8257303; the verifier prints all other exact fractions, including both upper prices for B. Active graph rows, complete domain coverage, all coefficients and each integer floor are checked. The optimizer used to discover weights is not needed for replay.

Place the pinned data dependencies as described by the preceding full-entry package. The last two arguments are the directories containing domain.py and localgraph.py in the linked whole-field and local-matching packages, respectively; both file digests are checked.

```
python -I verify.py ATLAS_DIR BASE_PY GEOMETRY_TAR_GZ FLINT_PY WHOLE_FIELD_DIR TWO_SPHERES_DIR
```
