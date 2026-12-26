# The entire N=4, D=379 endpoint is impossible

**Zhang, Yongxian.** Scope: the rank-38 fourth entry with no true 125 (two surviving formal supports), N=4 native true charge-one norm-23 fields; D is the number of unoriented genuine 016 axes. This subtracts one whole layer, not the whole N=4 shelf or the whole rank.

The [published D=379 reduction](https://github.com/mxym/math/commit/474818a3fa5d6d4b4a4183d18c7c1cab2247a580) gives L=G014/2 in {12,13}, g=2772, ordinary true U123=N=4, E=0, J=4. We use only these established equalities and the same original 221-coordinate necessary chart. Set A=G020/2, B=G333, C=C028/2. A counts the sign-pairs of nonzero neutral norm-20 vectors in all cosets, B counts the ordinary charge-three norm-33 shell, and C counts the sign-pairs of nonzero neutral norm-28 vectors in the native class. These are **raw** shell counts, not just signed-unit populations. Negation has no fixed point at positive norm; it preserves the native subgroup and permutes all cosets. Thus A,B,C are nonnegative integers.

* L=12. The exact bounds 288333/112 ≤ A ≤ 40155823/15594 force A=2575. Now B ≤ 1273/7719 forces B=0. With these two consequences, 704923/1911 ≤ C ≤ 34500547/93527. Both endpoints lie strictly between 368 and 369.
* L=13. Directly 6089035/16464 ≤ C ≤ 1341609/3626. Both endpoints lie strictly between 369 and 370; the upper gap to 370 is exactly 11/3626.

There is no permissible C in either case. In particular no graph realizes N=4,D=379 on either support. Combining the [previous range](https://github.com/mxym/math/commit/18e9cff4702fad8ad8757bf7e8978686ab204884) leaves 380 ≤ D ≤ 390 at N=4. No assumption is made about a split of the ordinary norm-33 shell into native and nonnative parts.

The seven exact dual certificates below evaluate against all 221 coordinates of the pinned original parent; all nonnegative row prices have strictly positive rational coefficients. The phase-specific row whitelist ensures A=2575 is never used before its proof and B=0 is never used in its own proof or on L=13. The verifier needs no optimizer, no floating-point calculation and no third-party packages.

    python verify.py source.zip base.py replay.tar.gz joint.b64 H0_directory nine_parent_verify.py

Use the same original raw files and parent source as [the predecessor](https://github.com/mxym/math/commit/474818a3fa5d6d4b4a4183d18c7c1cab2247a580).


Independent cold replay passed all seven original-coordinate exact identities. Both open integer intervals were checked strictly and contain no allowable native raw norm-28 unoriented population.
