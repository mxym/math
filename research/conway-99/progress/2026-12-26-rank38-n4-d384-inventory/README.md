# The N=4, D=384 slice needs 16 or 17 Fanos and all 693 edges doubly occupied

**Zhang, Yongxian.** This is a necessary condition for either rank-38 fourth-entry support without 125, not exclusion of this D slice. Write L for the unoriented genuine Fanos, g for the number of genuine 121s, U for the total genuine 123 population, C=C028/2 for the original unoriented raw norm-28 population. I and Q0 count the two nonnegative original 339 inventories in [the matching-shore theorem](https://github.com/mxym/math/commit/d55826b68d926f5cb17cc0d91c68b659edb6ba16). J counts native 123 negative edges with positive cap.

At N=4, D=384 one has E=0 by the [three-station argument](https://github.com/mxym/math/commit/52854f42a4bfc564e40610c67821a6b4ffd790c0), so all four genuine native 123s have independent positive shore. At least three are dark and, for the fourth, at most two 016s need be removed. For each such native Y let p(Y) count actual nonorthogonal Fanos, and put

    m(d,L) = max(0,ceil[(1000000 d + 874992 L - 390861061)/744792]).

The [hereditary single-field certificate and injective payment](https://github.com/mxym/math/commit/6df881ab4b99d4333fa6a2f8cb4417537deeb237) imply both the continuous four-field row there and the stronger **separate** rounding U−4 ≥ 3m(384,L)+m(382,L). Rounding only after summing would lose whole real Fano partners. We also impose the [physical W=49896a1913+16632a2837 bound](https://github.com/mxym/math/commit/c6ca0d0a42486b6b6e3f6b90a7de33b283b58be8), W≥264N+20J.

The 21 original-coordinate certificates imply:

| L | C | conclusion |
|---|---:|---|
|14|—|U≤32 but at least 29 nonnative targets are required, in addition to four native targets.|
|15|374|5406/9415 ≤ I+Q0 ≤ 2238/2989, with no integer between.|
|16|375|I=Q0=0 and g=2772. The alternative g=2770 requires the integer G020/2 in [574515/223,195815/76], strictly between 2576 and 2577.|
|17|376|I=Q0=0, g=2772, J=0 and U=46. All 42 nonnative targets are needed by the four native Y.|
|18|—|C is strictly between 377 and 378.|

No larger or smaller L is possible (see the rational enclosing prices in the verifier). We use that g is twice the number of edge rays and at most 2772; at equality every graph edge has both rays. Because I=Q0=0 in both survivors, every true original 028 has matching shores; this does not, from these prices alone, mean they are edgeless. C includes nonunit vectors and must not be confused with the corresponding true counts 351 and 352.

Run with the pinned original four inputs and the earlier verifiers as in the previous D=383 package:

    python -IB verify.py source.zip base.py replay.tar.gz joint.b64 H0_directory nine_parent_verify.py

Each source identity is checked in rational arithmetic on all 221 coordinates. Integer conclusions use explicit ceilings and floors. A surviving numerical relaxation is not asserted to be a graph.

Independent cold replay passed all 21 rational identities, including the three explicitly selected whole-fourth inequalities from the SHA-256-pinned joint inventory. The remaining L=16 and L=17 layers are not excluded by this package.
