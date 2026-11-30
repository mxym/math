# One-state compression and exponential growth from blank tape

This eight-state, two-symbol machine **does not halt from the standard all-zero tape**. Its intermediate count of ones grows exponentially in the number of completed calls; this is not a Busy Beaver lower-bound improvement. The specified halt transition has a finite-input meaning but is unreachable on the standard trajectory.

Use the following table, with states A–H and **start state B**. Renaming B to A and A to B is an ordinary standard-A normalization. Each entry gives the written symbol, move and next state.

| State | Read 0 | Read 1 |
|---|---:|---:|
| A | `1RC` | `1RH` |
| B | `1RG` | `1RD` |
| C | `0LD` | `0RC` |
| D | `1LE` | `0RD` |
| E | `0LF` | `1RB` |
| F | `1LF` | `1LA` |
| G | `0RF` | `1RZ` |
| H | `0LE` | `0RH` |

## Exact unary call semantics

At D on a zero at coordinate \(h\), let the only marks to its left be a dense bank of \(M\ge1\) ones ending at \(h-p-1\), where \(p\ge0\) is the physical gap. The tape strictly to the right of \(h\) is arbitrary. This positive call returns D at \(h+1\), at the same width \(p\), with an untouched right suffix and an output bank of \(f_p(M)\) ones. A D on an ordinary return marker 1 erases it in one tick, advances one, and increases the gap by one. There is no parity restriction on the prepared bank or gap.

At width 0, `D0 E1 B1` directly adds one mark and advances one, so \(f_0(M)=M+1\) and \(T_0(M)=3\).

For \(p\ge1\), D0 marks \(h\) as the outer ordinary return, E0 leaves the separator \(y=h-1\) blank and F0 fills the \(p-1\) temporary positions. F1 reaches A just left of the rightmost actual bank mark. When A1 sees a second mark, it preserves that second mark and moves right to H on the top mark. H1 erases that top mark and all temporary ones, H0 leaves the first separator zero and moves E one left, and E0 leaves the new separator blank. The next left scan starts one cell farther left; since the actual bank and separator both retreat by exactly one, the same scratch width is restored. Each such pass emits one literal zero to the right of the new separator and costs \(2p+3\) ticks.

After \(M-1\) such passes, the separator is \(y=h-M\), the original leftmost mark \(x=h-p-M\) is alone, and A0 writes \(x-1\) as the new one-mark bank. The distinct C sweep deletes \(x\) and all scratch marks; C0 at \(y\) moves left to D at \(y-1\). The new gap is \(p-1\), and the explicitly prepared instruction word is \(0^{M+1}1\), including the intact mark at the original \(h\). Execute its \(M+1\) positive calls at width \(p-1\) from bank 1, then clear the last return marker. The whole tape to the right of the original \(h\) is unchanged. Thus, with \(M_0=1\), \(M_{j+1}=f_{p-1}(M_j)\),
\[
 f_p(M)= f_{p-1}^{[M+1]}(1),\qquad
 T_p(M)=M(2p+3)+2+\sum_{j=0}^{M}T_{p-1}(M_j).
\]
This is a terminating induction for each prepared positive call, not a claim that the unbounded outer run halts. Each recursive branch is at a strictly smaller physical width.

## Removing an entire state from the hot loop

An expanded equivalent makes A1 enter G, and uses `G0=0LE, G1=0RH, H0=0LE, H1=0RG`. G and H then alternately erase the same consecutive run one mark at a time. Their zero exits are identical. Replacing that alternation by H's self-loop and redirecting A1 to H preserves each literal step count, updated cell, cursor motion and complete macro output. The resulting warm computation never visits G or B0. The table above spends G0 and B0 on startup, not on the recursion.

## Standard blank orbit

B0 gives a mark at 0 and moves G to 1, then G0 skips to F at 2. F0 fills positions 2 and 1; F1 reaches A at −1. A0 writes −1, C erases 0, 1 and 2, and C0 returns D to 2. These are ten literal moves. The sole mark is at −1: the actual physical width is exactly 2. No input was prewritten.

The foregoing recurrence gives
\[
 f_1(M)=M+2,\quad T_1(M)=8M+5,\qquad
 f_2(M)=2M+3,\quad T_2(M)=8M^2+28M+15.
\]
At the checkpoint after \(n\) complete native calls the head is \(2+n\), the bank is dense ending at \(n-1\), and
\[
 M_n=4\cdot2^n-3,\qquad
 t_n=10+\frac{128(4^n-1)}{3}-80(2^n-1)+3n.
\]
The whole right half-line at each checkpoint is virgin zero, so the next positive call always exists. Induction proves endless native calls, not just bounded failure to halt. G1 is never visited: the only G visit is the startup's G0 at a virgin 0.

This differs from the earlier [affine width feedback](https://github.com/mxym/math/commit/219908158e1e095cbbe3c05613d1a52f85f2b4c1) and [single-receipt width promotion](https://github.com/mxym/math/commit/51766819b7619defdfd4a48e423fc76444df2457). Here the hot state is released by exact equivalence of two scan modes, arithmetic uses one-bit commands, and the native trajectory stays at width 2 with a closed-form exponential bank. The recursive prepared theorem is for this same table, not another machine supplying an input to it.

Run `python3 verify.py` (standard library only) to check the literal input, word grammar and arithmetic clocks on finite cases, the macro-equivalent two-state scan, and the exact complete blank-stack checkpoint tapes. The proof above establishes the universal claims.
