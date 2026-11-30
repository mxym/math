# A boundary decoder for Kropitz's binary Ackermann machine

**Research note, mxym. This is not a Busy Beaver lower bound.** The eight-state table below has a genuine halt instruction and retains the six inner Ackermann windows. It distinguishes a one-pair boundary, a two-pair boundary, and a longer boundary. Its **standard all-zero A trajectory does not halt**; a two-register recurrence below proves this.

```text
1RB0LC_1LC1RA_1RE0LD_0RB0LG_1RF0RC_1RA1RZ_0LH1RB_1RF0LD
```

Notation: `U=01`, `V=11`, `I=1`, `K=011`, `T=V²`, `D=U⁴`; `F(L|R)` places state F on the first cell of R. A named suffix is an actual untouched right flank, not an assumed blank. Unless a left flank is explicitly named, it is blank.

## Certified interface

For every `m≥0` and arbitrary right suffix `R`:

| Entry | Exit | Raw steps |
|---|---|---:|
| `F(V K \| 0 U^m 00 R)` | `F(V K I V^(m+1) K \| R)` | `24m+71` |
| `F(V^b K \| 0 U^m 00 R)`, `b≥2` | `F(V K U^(b−2) K \| 0 U^(m+2) R)` | `6b+6m+32` |
| `F(P U K \| 0 U^m 00 R)`, any P | `F(P I V^(m+2) K \| R)` | `24m+53` |
| `F(V K K \| 0 U^m 00 R)` | `F(I V^(m+5) K \| R)` | `24m+127` |

In particular, if the first input ends in **four** zeros before `R`, apply the second row to the first two zeros. For `b=2` the last row removes the middle K entirely; for `b≥3` the third row consumes just one U and leaves the K delimiter in place. This is a physical distinction, not an external phase oracle.

Run `python3 verify.py` with Python 3 and system libisl (tested with `libisl.so.23`); nothing is installed by the verifier. For each entire parameter domain, the script expands a finite description of the instruction trace into integer relations of read/write events. At each time and tape position it finds the last preceding write, starting with the given tape as writes at time −1. It proves by emptiness tests that no read contradicts that last write, verifies every final bit, and rules out any read in the protected suffix (and the protected left flank of the third row). The fixed-window and small whole-return checks exercise a separate direct binary simulator.

## Why the blank orbit cannot give a record

Compared with m3, replace `G0=0LC` by `G0=0LH`, let `H1=0LD` copy `C1`, and set `H0=1RF`. The change in meaning only occurs at an m3 `G0,C0` pair. The six original primitive windows (Shift, Reflect, Turn, Skip, Spill, Close) have no such pair: their variable scan loops have no G0, and each G0 in their fixed entry/exit windows sees a 1 immediately to its left, so the next m3 instruction is C1. The respective counts of these fixed G0 sites are 0, 1, 1, 2, 2, 0. See the original finite-window decompositions in [ShiftTurn](https://github.com/maxilism/busy-beaver-research/blob/af146c4250ac4c269e180c7edd681ea92a112525/support/verification/bb-8-2/rank56/lean/ShiftTurn.lean), [Reflect](https://github.com/maxilism/busy-beaver-research/blob/af146c4250ac4c269e180c7edd681ea92a112525/support/verification/bb-8-2/rank56/lean/Reflect.lean), [Skip](https://github.com/maxilism/busy-beaver-research/blob/af146c4250ac4c269e180c7edd681ea92a112525/support/verification/bb-8-2/rank56/lean/Skip.lean), [Spill](https://github.com/maxilism/busy-beaver-research/blob/af146c4250ac4c269e180c7edd681ea92a112525/support/verification/bb-8-2/rank56/lean/Spill.lean), and [CloseWindow](https://github.com/maxilism/busy-beaver-research/blob/af146c4250ac4c269e180c7edd681ea92a112525/support/verification/bb-8-2/rank56/lean/CloseWindow.lean). The modified outer reset must be handled separately.

Put `R(c,d)=F(V U I V^c K | 000 U^d)`. The reference [ResetWindow](https://github.com/maxilism/busy-beaver-research/blob/af146c4250ac4c269e180c7edd681ea92a112525/support/verification/bb-8-2/rank56/lean/ResetWindow.lean) starts with 11 steps, then sweeps `c−1` pairs with `D1,G1,B0,C1`; neither part changes. In place of its final exit on a two-V prefix, our one-V prefix `V U I` followed by a left-facing D scanning a 1 takes exactly 49 steps to `F(V K I K | unchanged suffix)`. This finite flank-safe claim is checked directly in the script. The suffix at this point is `U^(c−1) 000 U^(d+2)`. Shift the first `c−1` pairs. Since `V K I=V U V`, this gives

```text
R(c,d) → F(V U V^c K | 000 U^(d+2)).
```

For any prefix P the relevant forms of [Prepare](https://github.com/maxilism/busy-beaver-research/blob/af146c4250ac4c269e180c7edd681ea92a112525/support/verification/bb-8-2/rank56/lean/Prepare.lean) are:

```text
F(P U V^e K | 000 U^s)
   → F(P V U I V^(s+4) K | 000 U^(e−3))    (odd e≥3)
   → F(P V   I V^(s+4) K | 000 U^(e−2))    (even e≥2)
```

These are alternative branches, not successive lines. For either branch Reflect, Turn and Shift leave `e−2` copies of U before I. Each Skip/Shift pair removes two of them and puts two U's after the three right zeros; odd e leaves one, even e leaves none. Blank padding is allowed only at the unoccupied ends.

For **even `c≥2` and even `d≥0`**, apply the even rule twice and the odd rule once. After the first even rule, the left run starts with `V² I V^(d+6)`, which on a blank left flank equals `U V^(d+8)` after padding one zero. After the second, `V I V^(c+2)` likewise becomes `U V^(c+3)`. The odd rule therefore gives the strict positive-time return

```text
R(c,d) → R(d+10,c).
```

From all-zero A the actual table reaches `F(V U V² K | )` in 85 steps. The same even/even/odd sequence, with blank padding, takes this to `R(8,2)`. The recurrence runs forever and never enters Z. For example the independent bare run confirms `R(8,2) → R(12,8)` in exactly 3,867 steps. The point of the construction is the certified delimiter action, not the magnitude of a nonhalting trajectory.

**Attribution.** The underlying m3 machine is attributed to Kropitz; the words, six inner windows and preparation/reset framework build on [maxilism's pinned Lean development](https://github.com/maxilism/busy-beaver-research/tree/af146c4250ac4c269e180c7edd681ea92a112525/support/verification/bb-8-2/rank56/lean), CC BY 4.0. The changed table, four decoder identities, new verifier, and nonhalting composition above are the research contribution in this note.
