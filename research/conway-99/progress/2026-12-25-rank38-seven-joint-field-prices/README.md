# Two ordinary Fanos preclude two nonliteral native 123s in the last rank-38 seven-color face

Zhang, Yongxian

Assume rank 38 and the residual **exactly seven** genuine families {016,020,121,125,127,226,337}. The following statements refer to this one support and not to the whole 018/026-absent entry. Ordinary Fano lines are counted without sign: d=G014/2. S=C123−99 counts nonliteral original/native 123 fields; E counts those with a positive edge. No assumption on E was imposed in the following conditional price:

**If d=2, then S≤1 (hence E=0).** The exact rational upper bound for S is between 1.93031 and 1.93032. Thus both previously possible two-field inventories, (d,S,E)=(2,2,0) and (2,2,2), are impossible. This does *not* rule out d=2, and the whole seven-color face is still open. The statement E=0 follows from the usual involution: if p,r form the positive edge of b then its cap is negative and D_pr−b is the other native unit 123 with positive edge pr (D_pr=d_p+d_r). The p,r coordinates remain +1; the cap remains −1. Its norm is 23, so the native charge-one classification gives a unit rather than a literal station (p,r are two positive sites). It is different because a private neighbor of p has odd coordinate in D_pr, so 2b cannot equal D_pr. Consequently positive-edge fields occur in distinct pairs.

Unconditionally on this seven-color face:
- **96,324 ≤ G337 ≤ 98,755**, and the genuine unoriented original/native 028 inventory U is at most **466**. The preceding lower bound for actual short same-positive-pair exchanges gives Q≥2G337−162162≥**30,486**; since each such short source pair has weight at most 2, there are at least **15,243** physical source pairs. They need not give distinct difference axes.
- Unoriented ordinary 022 stock L022=G022/2≤384. The ordinary Hoffman inventory satisfies **3≤G222≤165**; the upper endpoint is from the predecessor and its original/native substock C222 is zero. Raw ordinary G333≤280, G335≤311, G339≤208471, G444≤9566. These are not bounds identifying every field counted by those symbols as unit fields.

## Joint physical pricing

We use the [previous whole-field physical signature domain](https://github.com/mxym/math/commit/55f1113625d4ef020ae7369ead223f7705954c4e). Its color histograms are for an *entire field* and distinguish ordinary and original/native when moments are transferred to the global 221 variables. Previously a nonnegative quadratic in the signature of one marked point furnished a price. Here an expression need only have nonnegative **sum over the 99 actual points of an individual field**, even when its value at some of the possible points is strictly negative. Distinct center colors, edge reversals, wedges and unique triangle caps in the same graph cannot be optimized independently.

Fix a shell and a sector, with admissible value histogram x and color of a marked vertex j. Let n_(j,u) be the number of its sites of that color with neighbor signature u. Use ordinary first and falling second factorial moments of the concatenated vector of neighbor and far counts, separately for each center color. The other variables are the nonnegative counts of unordered triangles of each color multiset. The predecessor reconstructs from the SRG parameters the integer matrices Ax=b, Cx≤h for these variables (using x here as a variable vector only in the displayed matrix notation). Each site variable is ≤ its color population; each triangle variable is ≤231.

Each supplied joint shell price consists of an integer polynomial coefficient vector q (including one constant per center color), a constant correction c, and a sparse signed integer dual *for every single admissible histogram in this shell*. Subtract c from every center's constant to obtain the uncorrected costs v of the site variables, padded by zero triangle costs. For equality multipliers u and inequality multipliers w≤0, set r=1000 v−uA−wC. The whole-field sum of the corrected cost is at least
```
(ub + wh + Σ_i min(0,r_i) upper_i + 99000c)/1000.
```
The last term uses exactly 99 sites; it is not an assertion about every site individually. The checker proves this rational lower bound nonnegative for each histogram, with arbitrary precision integers. Then it reconstructs the exact coefficients of the price on the global atlas: use W−C in the extension-only sector, not a fresh copy of W. Multiplying by the corresponding positive field sector weights preserves its sign. Finally every listed result is recovered as a signed equality sum plus a nonnegative inequality sum on **all 221 original coordinates**, not as a solver status. The fraction in the conditional certificate bounds S directly using G014=4; E and S are *not* fixed. The only imported integral inputs are the previous proof's palette bounds.

## Reproduction

Use the [earlier seven-stock verifier](https://github.com/mxym/math/commit/55ba05fff7c18ce7806f524a77c922557d2cf0f4) and its three pinned replay inputs. WHOLE_FIELD_DIR contains domain.py and domain.b64 from the predecessor linked above. An offline python-flint import directory is an optional final argument. The following needs no optimizer, network, or machine-specific path.
```
python -I verify.py ATLAS_DIR BASE_PY SIX_TYPE_SCALAR_ARCHIVE SEVEN_STOCK_VERIFY_PY WHOLE_FIELD_DIR
```
The joint and objective witnesses are deterministic gzip/base64 JSON. Published endpoint prices, profile multipliers, and new physical forms can be checked independently of the software used to discover them.
