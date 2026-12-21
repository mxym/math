# The H=1 branch is impossible on the terminal rank-38 six-type face

Zhang, Yongxian

Scope: the rank-38 branch with selected types exactly {016,020,125,127,226,337}. H counts actual native Hoffman 22-cocliques, T=C123−99 counts genuine native 123s, and Q counts actual native339s with one negative double. Negative-triangle counts are unrestricted.

The previous certified branch eliminations left \(H=1\) possible only for
\[
(Q,T)=(0,0),(1,0),(1,1),(1,2).
\]
The [companion \(Q=1,T=2\) package](../2026-12-21-last-six-H1-Q1-no-T2/README.md) separately rules out both \(E=0,2\). For the remaining three cases \(T\le1\), so \(E=0\) since the positive-edge involution of genuine 123 makes \(E\) even. It suffices to exclude the three cases in the table.

| Q | T | Positive inequality multipliers | Signed equality multipliers |
|--:|--:|--:|--:|
| 0 | 0 | 42 | 97 |
| 1 | 0 | 42 | 97 |
| 1 | 1 | 45 | 94 |

All three exact 143-coordinate identities sum to the negative constant. They do not take any numerical bound on G337 as a premise.

## New geometric inputs actually used

1. **No second D0 companion on a paired usable direction.** See the [companion pure graph proof](no-double-D0.md). It gives the isolate charge
   \[
   n-S-3Z\ge u-2D-2F+4M-s_Q.
   \]
   The second companion's two attachments are actual marked caps. This enables a five-term exterior common-neighbor identity that contradicts pointwise nonnegativity, so no solver is involved in this geometric input.

2. **Paired-usable good edge supply.** See the [true-good (K) and parity proof](K-good-and-parity.md). Every saturated true236 has three negatively capped positive matching edges. On each single-path usable orientation of true028 there are at least two good isolated positive edges that reverse to non-saturated true236. For e=4 they are its two private edges, neither saturated; for e=5 the additional standalone fifth edge has a negative cap at the opposing center and is nonsaturated, and at most one private edge can saturate. These marked reverses are injective and disjoint from the saturated supply. There are at least \(2u-p_{\rm all}\) single-path usable orientations. The genuine negative-cap good supply is bounded by
   \[
   K-2P-F-4M-3E-G-2Z.
   \]
   Here the established K ledger rebates the false/shared-zero transports, and the disjoint \(Z\) actual 236 whole-P3 fields each contribute two negative-cap marked edges that are nonisolated, hence unavailable. Using \(p_{\rm all}\le P+s_Q\) and \(s\ge(3S-n+Z)/2\) results in the second displayed row below.

For both inputs use the parity bound for the usable count,
\[
u\ge3J_0-D-\tfrac32F-M-2V_s+4Q_0,
\qquad V_s=W-Q_0+2s_Q-n.
\]
Briefly, at an isolated positive root of genuine J0 there are four zero neighbors, and an even number have a negative link mate. A productive shared zero contributes one at both endpoints, a failed shared zero at exactly one endpoint, and a double-zero pair contributes two at each endpoint. Odd shared degrees charge distinct private negative-mate flags, and Q0's separate flags retain their two-per-source reservation. The finite three-pair bookkeeping is in the component proof. The check uses the resulting linear rows:
\[
\begin{aligned}
 &2W-6Q_0+5s_Q-n-S-3J_0+3D+\tfrac72F-3M-3Z\ge0,\\
 &2K+16W-48Q_0+36s_Q-24J_0+8D+10F-9S-13n-6E-2G-7Z\ge0.
\end{aligned}
\]

The T=1 certificate also uses the previously verified nine-slot positive-path identity for \(E=0\) (the [companion nine-slot proof](../2026-12-21-last-six-H1-Q1-no-T2/native123-nine-slots.md)). In its 137 ledger the same \(Z\) true236 fields add one to the baseline three positive isolates of a nonsaturated source, giving \(+3Z/2\) in the rare deficit, and reserve two nonisolated marked (++−) K edges. This is the same geometric debit used in the Q1,T2 package; those two types of costs apply to different inventories. For T=0 the older unit-six 137 refund and T0 shared-path budgets are used unchanged. No one-sided paired count, global unique-123 \(D\ge F+2M\), extra fifth-overrun inequality, or graph-angle population lower bound is used.

## Replay

Place `H1-last-three-empty.json.gz` beside `verify.py`. Run `python3 verify.py reduced138.json.gz station-atlas.tar.gz unres-source convex-source stock-source joint-source` with the [same six pinned public inputs](../2026-12-21-last-six-H1-Q02/README.md). It hashes the source arrays, reconstructs its rows over exact fractions, checks positive inequality multipliers, and checks all 143 coordinates. Both the no-double geometry and the K-good supply have been independently audited; all three algebraic identities passed local standard-library replay. Compressed proof size and SHA-256:

    20150 246450766cc49f6b195c02cdf7681c5501bd05a38bb6cc4bc38d7a9591438856

This excludes H=1 under this six-type hypothesis only. It does not exclude H=0, the entire terminal face, or all rank-38 candidates.
