# One simultaneous raw-123 and 016 price on both fourth-entry supports without true 125

Zhang, Yongxian. Let N be the number of *native* genuine positive-charge 123s, U the number of **all** genuine positive-charge 123s, E the number of their positive edges counted over the native fields only, J their negative-edge/positive-cap incidence total, D the number of unoriented true 016s, and L the number of unoriented Fano lines. In the fourth rank-38 entry missing true 125 (both the eight- and nine-color supports), no assumption on N, D or E is needed for
```
82 U ≤ 1694 D + 700 L − 591834 − (65807/4) N + (70217/72) E.
```

This revisits the [six-D native price](https://github.com/mxym/math/commit/8160929862ea9620b24093c2a871d794f6d3e4a3) without treating its N=4, E=0 substitutions as equations. The required physical replacement is a lower bound for W=49896a1913+16632a2837. Counts are taken on distinct translations Z=Y−d_p and their negatives, with oriented translations traced by the doubled station. For an independent-positive native Y the six Z and their reverses contribute at least 264+20j, by the [signed native 028 triple proof](https://github.com/mxym/math/commit/c6ca0d0a42486b6b6e3f6b90a7de33b283b58be8), where j counts its negative edges with a positive common cap. If the positive shore has an edge it has exactly one; the negative shore is a matching with two edges, so j≤2. These fields each pay at least 145 even without the reverses by the [unrestricted native triple charge](https://github.com/mxym/math/commit/cec19605963b92fbc6abfbe9f6e7237a877e1806). Since there are E fields of the latter kind, in all cases W≥264N+20J−159E. Distinct natives do not reuse a translated field; reversing to a positive-double is used for independent natives only, where it has no negative double, as in the preceding published orientation proof.

The original nonnegative multiplier on W−264N−20J was 637/72. The signed equation multipliers for N−4 and E were 65807/4 and 15533/36. Release both equalities, substitute the valid new W row, and collect terms; this gives the displayed affine price. The old multipliers do not use any four-payer/bright-payer row, or the fixed-D equation. The verifier checks this fact by inspecting the actual used positive and signed multipliers and tests all 221 original coefficients with rational arithmetic (33 nonnegative rows, 56 identities). It pins the earlier six-D verifier and its certificates by SHA-256. To reproduce, use the six literal input arguments from the [six-D proof](https://github.com/mxym/math/commit/8160929862ea9620b24093c2a871d794f6d3e4a3) followed by that proof directory itself as the seventh argument to `python verify.py`. No optimization software is needed.

For example U≥N, E is even by the involution on the positive-edge mate, and E≤N. With L=0,...,10 the resulting integer lower bounds on D are:
```
N0 350 349 349 349 348 348 347 347 347 346 346
N1 360 359 359 358 358 358 357 357 356 356 355
N2 368 368 367 367 367 366 366 365 365 365 364
N3 378 378 377 377 376 376 376 375 375 374 374
```
For N≥1 there is also the complementary uniform D≤390: any supposed D≥391 falls in the D≥387 all-dark, independent-positive regime of [the physical 016 station bound](https://github.com/mxym/math/commit/d8af5c47af2f08891b078eee1e92353bba8c3058). Choosing any one real native 123 and applying the [marked wedge inequality](https://github.com/mxym/math/commit/9ae751fd4fc6389878bcca4170d5c4b60788c5ea) gives 120000000 D≤46900592004 (hence D≤390). No such single-native upper bound is asserted at N=0.
Independent cold replay reproduced all 221 original coefficients with 33 nonnegative inequalities and 56 signed identities, and every integer cutoff in the table. The relaxed bound is valid for both fourth-entry no-125 supports at any N; it is a necessary condition and not a whole-entry exclusion.
