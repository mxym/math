# Only six marked supports remain possible in the fourth rank-38 entry

Zhang, Yongxian

Assume the rank is 38 and that there is neither a genuine 018 nor a genuine 026. **No other absence is imposed.** In particular every nonunit raw 026 translation of a genuine 121 is retained. The following prices hold together, though the extrema in the separate rows need not be attained together.

| Graph-wide actual quantity | Required range or lower bound |
|---|---:|
| Unoriented genuine 024, L24 | 538–25,021 |
| Positive-charge genuine 226 | ≥3,433 |
| Positive-charge genuine 125 plus genuine 230 | ≥11,284 |
| Positive-charge genuine 121, g | ≥624 (paired; exact rational >622.58) |
| Positive-charge genuine 337, B | 77,787–97,650 |

These counts are of actual marked fields, not a count of graph isomorphism classes. The 125 price uses the genuine sector 344·U125, **not** raw G125 which contains doubled translations of 016. Both the 226 and 230 prices also use the genuine sector. The physical involution pairing genuine 121s, according to the fixed positive edge as in the [121 direction count](../2026-12-21-all-rank-two-direction-cap), upgrades the unconditional integer ceiling 623 to 624. The formerly known 016 range 67≤D≤433 is unchanged.

**Support consequence.** The [whole-domain 513-histogram cover](../2026-12-21-rank38-six-type-convex/README.md) already gives at least 1,861 genuine 127 fields, directly (the source objective is 344·U127, not raw G127 including nonunit 226 translations), so 127 is compulsory. The [whole fourth-entry prices](../2026-12-26-rank38-fourth-angle-five/README.md) give N016>0 and N337>0; positivity of actual 020 follows from the [whole-entry independent H≥92 theorem](../2026-12-22-rank38-no018-026-020-at-least184.md). Together with the table, all seven types
```
016, 020, 024, 121, 127, 226, 337
```
are mandatory. Among the other three allowed listed types {125,228,230}, at least one of 125 and 230 must be present. Thus **at most six formal supports** remain within the ten-type census: exactly the two eight-colour extensions +125 and +230, three possible nine-colour extensions (all three pairs of extra types), and the full ten-colour support. These are necessary palettes: no surviving one is proved realizable. The fourth entry and the other three rank-38 entries remain open.

## Integer trace on three distinct physical site classes

Write f for one representative of each actual 016 line, D for their number, and M=Σ_ffᵀ. In the diagonal entries of M, the sum is 16D. Over the 693 unordered adjacent pairs, the sum is −32D: each 016 support is a four-regular bipartite graph on its eight positive and eight negative points. Over the 4,158 unordered nonadjacent pairs the sum is 24D: a single support contributes 56 same-sign pairs and 32 opposite-sign nonedges. All entries are integers, including possibly negative nonedge entries.

For any integers n,e,s use t²≥(2h+1)t−h(h+1) for *all* integer t. Use t=Mii for diagonal entries, t=−Mij on edges and t=Mij on nonedges; remember each off-diagonal term twice. Consequently
```
tr(M²) ≥ [16(2n+1)+64(2e+1)+48(2s+1)]D
          −99 n(n+1)−1386 e(e+1)−8316 s(s+1).
```
Alternatively compute the same trace using the inner products. In this entry the absolute angles of distinct 016s are 0,1,2,4: angle three requires a [signed-unit 026](../2026-12-22-angle-three-theorem-121-targets-and-orbit42.md), and five, six, seven and eight were independently excluded in all ranks; the [complete six exclusion](https://github.com/mxym/math/commit/8e5c77ac438d7e63e1415fdaba262452f091ddf0) is essential here. Thus tr(M²)=256D+2b1+8b2+32b4. We **do not** set b4 or L24 to zero. The all-rank [real triple-fan stock](https://github.com/mxym/math/commit/af7ac969e8c13f046eed682e4e1757759b592b76) together with b6=0 gives D≤433.

The other ingredients are the same unrestricted and whole-fourth physical rows as in the previous checks, including the actual second harmonic, native norm-two contribution, 042 edge inventory and the 513 whole-field histogram prices. The rank-38 bound 112−G014 uses the unrestricted [56 unoriented Fano cap](../2026-12-24-rank38-eight-and-fiftysix/README.md); G222−G014 is nonnegative by the actual [Fano–Hoffman matching](../2026-12-24-rank38-expensive-d0-fano-matching.md). For full derivations of parent stock and histogram rows see the [confirmed no-024 face](https://github.com/mxym/math/commit/90798ce21cceb7f13e1a965d857ca51fa2583600), the [physical 042 inventory](../2026-12-25-rank38-independent-042-whole-entry-bracket/README.md), and especially the [full fourth-entry verifier](../2026-12-26-rank38-fourth-angle-five/README.md) for the finite-field kernels and signed histogram receipts. The distinct-bucket correction used in the last of its four positive finite kernels is paid by C028/2, not the smaller signed-unit native 028 stock. All whole-field labels called here start with `allfourth/`, never `no121whole/`.

## Reproduce all seven rational identities

Use the same three pinned original files as in the fourth no-024 proof and the already published `2026-12-26-rank38-fourth-angle-five/joint.b64` as fourth input:

```
python3 -IB verify.py rank38-four-families.zip \
    ../2026-12-24-rank38-global-small-shelf-prices/verify.py \
    ../2026-12-21-rank38-six-type-convex/replay.tar.gz \
    ../2026-12-26-rank38-fourth-angle-five/joint.b64
```

The ZIP can be assembled without regenerating the atlas from the 13 numeric b64 segments in `../2026-12-23-rank38-four-family-overlap-2986/`. All four inputs are pinned by digest. The check reconstructs all 221 original coordinates, checks strict positivity of every nonzero inequality multiplier, permits only physical zeroes forced by the two stated absences and established angular theorems, and compares the exact multipliers with each target. It uses no LP solver or floating values. As usual it imports the prior theorem for each physically valid row rather than reproving all the upstream geometry. No rank-42, exact-eight or no-121 inputs occur.

An independent cold replay using the four complete original repository inputs reproduced all seven output ceilings in 221 coordinates with the same 66/29/34/33/27/37/26 positive-row counts. It exited zero.
