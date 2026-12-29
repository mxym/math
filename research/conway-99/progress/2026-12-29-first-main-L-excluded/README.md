# The five-marker 020 support is excluded in the first rank-38 entrance

> **Dependency status (2026-12-29): provisional.** The finite obstruction in this directory remains valid under its stated input constraints, but the unconditional palette exclusion is under correction. The upstream nonunit-028 classification invokes absence of genuine 123, which is not one of the twelve tracked marker families. Until that implication is established or the nonunit cases are covered without it, do not use this directory to infer an unconditional five-marker exclusion or the resulting support census. The independent finite replays alone do not establish that dependency.

Zhang, Yongxian

**Theorem.** In the Conway (99,14,1,2) problem, the rank-38 entrance with genuine 018 but no genuine 026 has **no** five-marker support L = {018,020,125,127,337}. None of the previously possible integers 2369 through 2416 for the number of actual 018 lines remains. This eliminates one entire support, not the first entrance. Of its two previously surviving five-marker supports, only W = {018,125,127,230,337} remains. The five-marker nomenclature concerns the [tracked marker families](https://github.com/mxym/math/commit/2eca0c6a239eb2051626ce94a620cd89b6153f72), not absence of the auxiliary 022/028 shells.

Fix an unoriented norm-28 axis with j distinct unordered decompositions into genuine 018s. By the actual four-corner census and the absent markers in L, every unordered pair of these decompositions yields a physical box of type (22,22,28). Such a box has one, not two, long norm-28 axes; fixing that axis and the unordered pair recovers the box. The two 022s have independent shores in L. In the normalization of the [020/022 ledger](https://github.com/mxym/math/commit/66abf41b34036b9aad3226a66bce7325282d8ee8), write U0,U1 for actual boxes with a native or nonnative long axis. The respective sums of binom(j,2) are U0,U1. The corresponding sums of j are c4 and a4-c4: orient an 018 pair to acute angle 4 and take the difference. Sign reversal and order do not create extra decompositions. A native sector is a set of actual axes, not a count of formal residue classes.

The [unit-028](https://github.com/mxym/math/commit/aa53cc3db1a22e975a87b84a8bb5f04fd6ade0db) and [nonunit-028](https://github.com/mxym/math/commit/3350e147f824e8d0713c7b3589f11b887c78780f) exhaustive theorems exclude three mutually orthogonal splits in L. Orthogonality of each midpoint family follows here since the two shorter box axes have equal norm. This gives j ≤ 2 on *both* kinds of 028, with no Fano refund. Since 2 binom(j,2) ≤ j for j=0,1,2, each difference in the left column must be nonpositive:

| Quantity | Independently verified lower bound from older necessary constraints |
|---|---:|
| 2(U0+U1) - a4 | 142374 |
| 2U0 - c4 | 1255 |
| 2U1 - (a4-c4) | 140799 |

The first line alone contradicts the cap. The last two are separate certificates; their separately optimized integer bounds need not sum to the first. They show a failure in either residue sector, not an assumed independence between sectors. These lower bounds use the older relaxation, *without* any two-split upper bound as a premise. In particular neither the later Fano-one suggestion nor the exploratory 19-split 022 clique search is used for this exclusion.

**Reproduction.** Run 'python3 -IB verify.py' in the released proof directory. For standalone replay pass (in order) the atlas zip, base verifier, stock verifier, station archive, and 337 flags file as in the linked 020/022 ledger. The solver-free program checks all 221 coordinates exactly, nonnegative multipliers, and sign-unrestricted equalities; it regenerates the finite ledgers and verifies three certificates. The relaxed ordinary-016 interval D=0..12 covers the actual D=0 forced in L. J=0..42 is entirely covered, and no subdivision or untested endpoint in N is omitted. The lower-bound certificates are separate from the two physical cap proofs linked above.
