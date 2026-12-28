# Eight exact prices for both surviving fourth supports, after the parity endpoint exclusion

Zhang, Yongxian

Let D count unoriented ordinary 016 axes, U the genuine positive-charge 228 fields, V the genuine positive-charge 230 fields, and A the genuine positive-charge 125 fields. On both remaining supports of the rank-38 fourth branch, including when U is positive, the following are simultaneous necessary conditions:
```
98 ≤ D ≤ 141;   0 ≤ U ≤ 325;
446 ≤ V ≤ 3782;  15526 ≤ A ≤ 19797;
A+V ≥ 18568;   A−V ≥ 11743.
```
These are bounds for actual integer fields, not evidence that any line of the table is realizable. No whole support is excluded.

The eight files lift the exact [original-coordinate two-sided inventory](https://github.com/mxym/math/commit/3b8156fb8719f3ac6dce0f41ae91f0966b474d35) with the new [parity cap D≤141](https://github.com/mxym/math/commit/022ff46879e6ab014e668aae9c8f45389c1daebc). The previous Q0=0 pricing is now applicable on both supports by [the root-complete rank-38 exclusion](https://github.com/mxym/math/commit/2f9b94795e176ec13dce24c4ec065b5cd23995f8); none of the files silently assumes U=0. Each price is a nonnegative rational combination of valid raw inequalities and a signed rational combination of identities; all 221 coordinates, including the constant, are checked exactly. An upper bound is reproduced by pricing the *negative* of the target. The D upper bound is supplied by the parity theorem itself; the Dmin certificate in this package pays its lower bound. The original implementation's prior no-230 verification function is never invoked: only its source-table constructor is used.

**A joint rather than rectangular inventory.** Every paid copy of 141−D, U and 20−2F in a certificate is available pointwise, where F counts unoriented Fano fields. Specifically, if a file has exact constant v and respective multipliers k_D,k_U,k_F then
```
target ≥ v + k_D(141−D) + k_U U + k_F(20−2F).
```
These coefficients appear verbatim as `stationCap`, `U`, `tenFano` in the inequality list (absent means zero). Even dropping U and F corrections already gives:

| D fixed | U upper | V | A | A−V lower |
|---:|---:|---:|---:|---:|
| 98 | 4 | 1155…1347 | 18521…18592 | 17174 |
| 110 | 93 | 957…2026 | 17685…18928 | 15658 |
| 125 | 206 | 710…2876 | 16640…19349 | 13764 |
| 135 | 280 | 545…3442 | 15944…19629 | 12501 |
| 141 | 325 | 446…3782 | 15526…19797 | 11743 |

For the U upper the two legitimate bounds from Umax and Dmin are both used, since Dmin pays a positive U multiplier. All displayed values use rational ceilings and floors, not approximate optima.

Run `python -IB verify.py` from this directory in a checkout. For a split checkout set `CONWAY_PRIOR` to the physical pricing package used by the earlier [original-coordinate package](https://github.com/mxym/math/commit/204ec1ed762439789ebb36b8178c484c07a1767c), and pass the same five source arguments as its verifier.

