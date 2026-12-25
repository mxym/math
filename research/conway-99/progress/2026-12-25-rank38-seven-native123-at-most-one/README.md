# At most one nonliteral native 123 on the entire seven-family face

Zhang, Yongxian

On the rank-38 residual support **{016,020,121,125,127,226,337}**, the number of nonliteral native 123 fields satisfies **S=C123−99≤1**, irrespective of the ordinary Fano or positive-edge inventory. In particular **E=0** and the nonunit native 028 line count N=6S−E is either 0 or 6. This does not assert the same bound for *ordinary* 123 fields G123. Neither does it exclude the seven-family palette, the wider branch without genuine 018/026, or rank 38.

The [previous joint occupation proof](https://github.com/mxym/math/commit/40bc60b5e833cac51d49154baa84c1cc9ac98b4f) ruled out S=2 only when there were two ordinary Fano lines. Here a single exact 221-coordinate identity yields the upper bound 1.94012984… on S in the mother cone, **without fixing d, S or E**. Each one-sided multiplier is positive. All new whole-field quadratic prices in this identity are proved uniformly; the choice of trial points at which some were discovered does not restrict their validity. Every such price is checked on all admissible physical histograms in its shell with signed integer multipliers and the mass-99 correction described in the previous proof. The direct bound and integrality imply S≤1. The positive-edge involution on distinct native fields from the previous proof now implies E=0. For N see [the native 028 stock decomposition](https://github.com/mxym/math/commit/5d9bd8c966ed132b47318f22c535c2f2d12754fc).

Further exact prices using these necessary conditions give G016/2≥**375** and G337≤**98,753** (its previous lower bound is 96,324). For d=G014/2 the exhaustive physical alternatives are:

| Ordinary Fano lines d | Ordinary Hoffman cocliques G222, at least | Actual weighted five-site middle flags, at least |
|---:|---:|---:|
| 0 | 10 | 383,033 |
| 1 | 17 | 73,372 |
| 2 | 25 | 70,282 |

Thus there are always at least **10 ordinary Hoffman cocliques**, compared with **zero native** ones, and at least **70,282** weighted flags. These flags count real pairs of 020 lines at middle products, a marked common square, corner and extra shared neighbor with multiplicity and weights as in the [original middle-flag demand](../2026-12-23-last-seven-direct-middle-fivenode-demand.md); they are not distinct five-point subsets. The comparison to the earlier 66,241 uniform bound uses exactly the same flag weights. For each d the checker verifies the rational lower price of the previously established right hand side (no smaller than 595828.39, 570668.95, 546630.58 respectively) and then takes the integer ceiling after multiplying by 9/(14+56[d>0]). We do not attribute this sharpening solely to E=0; it also uses the stronger joint-field prices.

## Reproduction

Use the [public earlier seven-stock verifier](https://github.com/mxym/math/commit/55ba05fff7c18ce7806f524a77c922557d2cf0f4), its three pinned atlas inputs and the [preceding physical domain](https://github.com/mxym/math/commit/55f1113625d4ef020ae7369ead223f7705954c4e). The argument WHOLE_FIELD_DIR supplies that last package's domain.py and domain.b64. All additional joint histogram and objective receipts used here are included. Python and python-flint suffice; an optional final argument can point at an offline import tree.

```
python -I verify.py ATLAS_DIR BASE_PY SIX_TYPE_SCALAR_ARCHIVE SEVEN_STOCK_VERIFY_PY WHOLE_FIELD_DIR
```

The unrestricted S≤1 witness is verified *before* E=0 and S≤1 are imposed. The Fano-dependent prices are then replayed using G014=2d for d=0,1,2. This proof concerns necessary inventories and does not presume existence of a graph meeting them.
