# Terminal-six integer edge-count refinement

Zhang, Yongxian

Combining the [published double-private-deck package](../2026-12-22-terminal-six-double-private-deck/README.md) with these two-sided integer exclusions gives **99,311 ≤ G337 ≤ 100,284** for the terminal rank-38 six-family face. The only modified case is H=0, Q=1, T=E=0; all other case intervals from that package and its pinned low-tail predecessor continue to apply. In particular their minimum is 99,328 and maximum 100,273. The result is still a necessary interval, not construction or exclusion of rank 38.

The count I contains all true native oriented 028 fields. Negation is a fixed-point-free involution on those nonzero neutral signed-unit fields, so I is even. J0 counts the genuine native 339 fields with their three positives independent; it is an integer. Neither argument needs a symmetry of a putative graph.

* If B≥100285, four exact rows force 259<J0<261 and 1040<I<1044, hence J0=260 and I=1042. A fifth exact Farkas certificate rules out this joint slice.
* If B≤99310, two exact rows force 1096<I<1100, hence I=1098; in this slice two exact rows force 287<J0<288.

There are no assumptions on GX or extra shell counts. All nine records use only the published case chart with the two published double-private-deck rows, the indicated temporary hypothesis on B, and the indicated proved integral equalities.

For standard-library replay, pass the [original public low-tail verifier](../2026-12-22-terminal-six-low-tail-envelope/verify.py), its six original pinned source inputs, and the three gzip files (upper bounds, lower bounds, upper empty) in that order.

* up: 25848 gzip bytes; SHA-256 `e028c85be5f9854680220015df2878113bc02e855f1634a2d4ab28601ba494a5`.
* low: 21419 gzip bytes; SHA-256 `99c20448433f4414135ab8233297794bf23b60e7b7abaa14657f77b6b4ddccfa`.
* empty: 7292 gzip bytes; SHA-256 `b3048f049e759a4ea9339bd8ae2442a3ae1342c55a87ea77ba0a8111041b3b01`.
