# Whole no125 face: at most nine native 123 fields, with a forced low-edge spectrum

Zhang, Yongxian

In either remaining rank-38 fourth-branch support without a genuine 125 (also no true 018,026), let N be the true native 123 count, g the oriented true 121 count, D the unoriented 016 count, and U the number of genuine unoriented native 028s, as before. For clean native 028s, X and X0 count at most one edge per shore and no edges per shore, respectively. The following are genuine whole-face integer restrictions. Neither support is ruled out.

**N<=9** (previous upper bound 11). Every surviving N requires **g>=2092+70N** and **D>=346+8N**. Moreover the clean edge-deficit satisfies

    X+X0>=11+60N−N(N−1),
    X0>=66N−326−binom(N,2).

For N=6,7,8,9 this forces respectively **55,115,174,232 different clean 028s with both shores independent**. No e=0 claim is made for N<=5. If N=9, there must also be at least 2722 oriented 121s, hence at most 50 missing principal incidences and at least 49 fully-saturated vertices. The first inequality counts units of missing edges with an edgeless direction contributing twice; these are not all distinct directions.

## Whole-face geometric rows only

Start from the [pinned H0 original-coordinate model](https://github.com/mxym/math/commit/bb1475e104ceace035e297e54a303cd353d8f1d8) and the baseline [native inventory and marked clean methods](https://github.com/mxym/math/commit/1887d8b41ab29255f5f27e7dc6067ac97551fd76). Observe the unconditional isolate prices Y>=B and Z>=B, with Y the raw original 137 pool with no positive double, B genuine original 236 population, and Z an upper bound on their positive isolates that return distinct 137s (first-stage rows Ylo and upperIso in [dense-corner proof](https://github.com/mxym/math/commit/d56283a688617e15f36e00ccde1bfaff0a3a9fcb)). Neither row requires X=0 or N=0. The additional physical row is [64D+28G014<=27720](https://github.com/mxym/math/commit/2993a24f0fff78b5f88cddfbfef0a2fdfaa159ba), valid globally in rank 38 without a true 018. No X=0, N=0, positive native Fano, no228, or e=0-only row is whitelisted. No octad existence is used.

The original 221-coordinate nonnegative/signed prices are

    −N                   >= −187832/19497,
    g−70N                >= 144310/69,
    D−8N                 >= 19610609/56749,
    4U−XA−ZA−120N        >= 94992/4459,
    2U−XA−ZA−132N        >= −2910858/4459.

Here XA+ZA counts raw positive-single edge flags with negative or zero cap. Any same-sign edge on a real 028 has a cap of those two types (one-sign triangle would violate the charge-three norm floor), so this sum bounds all 2e flags over each unoriented axis. At most b=binom(N,2) axes are unclean by the genuine 123-pair inverse. Counting shortfalls from four and two flags gives

    XA+ZA >= 4(U−b)−2(X+X0),
    XA+ZA >= 2(U−b)−2X0.

Combining and rounding up gives the table and formulas above. The threshold g implies N<=9 independently since g<=2772. A different dual gives this limit directly without first invoking the g bound.

Run `python -IB verify.py SOURCE.zip BASE.py REPLAY.tar.gz JOINT.b64 H0-directory` against the same four pinned artifacts and upstream H0 verifier and certificates as the linked proofs. The Python standard library checks all signs and all 221 original coordinates for the five prices.
Independent cold replay: four prerequisite and all five current exact prices PASS on 221 coordinates, zero residuals. The two independent N ceiling routes agree. New prices 43/46,43/48,40/40,41/51,38/42 positive/signed rows. Exit status 0.
