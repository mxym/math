# Exact integer exclusion above 100,260 on the terminal six-family face

Zhang, Yongxian

The public [all-T/E](../2026-12-22-terminal-six-positive-T-envelope/README.md), [double-private-deck](../2026-12-22-terminal-six-double-private-deck/README.md) and [integer-edge](../2026-12-22-terminal-six-integer-edge-refine/README.md) packages give the general six-family interval and close all other slices above 100,243. This package excludes B=G337≥100261 in the sole larger remaining slice H=0, Q=1, T=E=0. Thus the updated whole terminal-face interval is **99,311 ≤ G337 ≤ 100,260**. No other rank-38 face is covered.

The tree has 404 nodes and 198 closed leaves. A binary split on an integer k at r covers k≤r and k≥r+1. An interval node first verifies exact nonnegative duals for k≥l and −k≥h, then covers every integer from ceil(l) to floor(−h), inclusive. If none exists that node closes. Each Farkas leaf verifies a nonnegative sum equal to −1 in the affine chart. Interval duals assume only B≥100260, a logically weaker hypothesis than the target B≥100261; Farkas leaves may assume the latter. All branch hypotheses are reconstructed from the tree, not trusted as external equalities. There is no reliance on a floating status or on new geometric inequalities.

## Physical integer coordinates actually used

* **B, G014, G123, G222, G333, G335:** whole-graph raw integer field counts at the indicated shells, using the published G normalization. No extra parity is imposed on these.
* **J0:** genuine native339 fields with three independent positive singles. **P:** their productive single-shared-zero positive pairs. **GX:** the exact productive Q0 shared-zero count here (all other Q shapes vanish at T=E=0).
* **Ihalf:** half the number I of true native oriented 028 fields; f↦−f pairs them freely. **Rhalf:** half their total positive-edge count R; paired f and −f have equal positive-edge counts, since a neutral unit f satisfies d_N=d_P+4f and summing over its two sign shores gives equal internal edge counts. T=0 implies R here contains no false028 contribution.
* **Spar:** (S−1)/2, where S counts genuine236. This follows from the published S≡Q mod2, here Q=1 (main 1b74856d). **ndiffhalf:** (N−S)/2; the exact T=0 ledger gives N=7S−2R+4(P+GX)+2X, so the difference is even.
* **X, K:** the integer physical triangle-flag counts 693·a3715 at native339 (+,0,0) and 693·a3660 at raw native236 (+,+,−1). **W:** the earlier integer linear 236/339 ledger (here 7S+18J0+11Q0−2R−2D). **Y:** the integer remaining raw137 count from the same ledger (here C137−14I−D).
* **m0 through m4**, as used: unordered actual D0 companion-pair counts in the indicated masks, in the order of the published eleven-entry private-deck table; there is no averaging.

## Replay

Run `cat tree.b64.part{01,02,03,04,05,06,07,08,09,10} | base64 -d > tree.json.gz` to reconstruct the single gzip, 322236 bytes, SHA-256 `9c0adc74823b1eaaaa8f87b3e1c6217a81ccc8306b355037e762e4aa47eae134`. Pass the original SHA-pinned 3d9c83e low-tail verifier, its six exact original public source archives, and the decoded gzip to this verifier, in that order. It also reconstructs the [published double-private-deck rows](../2026-12-22-terminal-six-double-private-deck/README.md), including the weaker two-flag third-line row; these are bounds on the same inventory and are not added. Python's standard-library Fraction is sufficient; python-flint 0.9.0 is a faster exact arithmetic backend when installed. Set CONWAY_PURE_PYTHON=1 to force the fallback. Neither SciPy nor HiGHS is needed for replay.
