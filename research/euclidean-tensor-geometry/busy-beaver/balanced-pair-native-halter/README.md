# A native eight-state halter: 1,236 steps and 48 ones

Two separate deterministic two-symbol machines share a balanced pair printer. The first implements an exact prepared arbitrary even-width recursion and has no stop instruction. The second genuinely halts on the standard all-zero tape: **1,236 literal steps and 48 terminal ones**, after nine complete width-two calls. The second table does not implement the first table's higher-width recursion. Neither machine improves a known Busy Beaver bound.

## Convention and the fixed tables

Every row lists its read-0 and read-1 actions, each as write, move, next state. All tapes are two-sided. Z is the only terminal state; its one final instruction is counted.

| State | Evaluator 0 | Evaluator 1 | Native halter 0 | Native halter 1 |
|---|---|---|---|---|
| A | 0LB | 0RC | 0LB | 0RC |
| B | 1RB | 1RD | 1RB | 1RD |
| C | 1LF | 0RH | 1LF | 0RH |
| D | 0RG | 0LE | 0RG | 0LE |
| E | 1LC | 1RB | 1LC | 1RB |
| F | 0LF | 1LA | 1RZ | 1LA |
| G | 0RD | 0RD | 1RH | 0RD |
| H | 0RH | 1LE | 0RE | 1LE |

The native start state is D on cell 0. Relabel D as A to use the conventional starting-state name. In the prepared evaluator, the entry is D at h, actual `11` at h,h+1, a dense bank of odd size M≥1 on [h−p−M,h−p−1], no other marks strictly left of h, even width p≥0, and an arbitrary right tail from h+2 onward. Exit is D at h+2 with the same width, complete new bank, and unchanged right tail.

## Exact evaluation at all even widths

At width zero, D1/E1/B0/B1 fill the two positive input cells and advance by two: F₀(M)=M+2 and T₀(M)=4. For positive even width, D1 clears h. E0 and C0 write the two cells of the first `11` immediately left of h. F scans left across p−2 true zero scratch cells to the old bank top. A1 and C1 erase the two newest old marks. H scans right through precisely p−2 zeros to the first half of the most recent print, preserves it, and calls E one cell left of it. Thus each nonfinal pass moves the right edge of the bank and the print position left by the same two cells, taking 2p+2 steps; the scratch width never changes.

At the final singleton x, A0 **leaves x−1 blank** and moves left to x−2, entering B. B0 loops for exactly two cells, putting marks at x−2 and x−1; B1 then recognizes the already marked singleton x and moves to D at x+1. This makes the fresh seed three, rather than depleting the hierarchy into a constant increment. D/G skip the p−2 scratch cells in `00` pairs. The next word is exactly (11)^((M+1)/2) followed by the ordinary `01` at h,h+1. Every child at width p−2 consumes two cells and keeps that width, including the left boundary of the next child. At the end, D0/G1 clear the ordinary second bit and advance to h+2, restoring the parent's width. Only h,h+1 or cells to their left have been used.

Writing k=(M+1)/2, u₀=3, u_(j+1)=F_(p−2)(u_j), the exact result is
```
F_p(M) = u_k
T_p(M) = M(p+1)+p+5 + sum_{j=0}^{k-1} T_(p−2)(u_j).
```
Indeed the positive prologue D1 takes one, the k−1 pair burns each take 2p+2, the last raw burn/seed takes p+5, the scratch advance p−2, and the ordinary return two. In particular F₂(M)=M+4, F₄(M)=2M+5 and F₆(M)=8·2^((M+1)/2)−5. The prepared evaluator has no Z and its standard blank start is simply an endless D/G zero scan.

## Native halter: invariant and exact checkpoints

The native halter changes only F0, G0 and H0. For p∈{0,2}, none of these three instructions is executed in the exact entry-to-return macro: width zero only uses D1/E1/B0/B1; at width two, the raw scratch between bank and printer has length zero, all D/G ordinary returns see a physical second 1, and no H0 or F0 scratch scan is needed. Hence every legal prepared width-two call is still exact in this same halting table, with F₂(M)=M+4 and T₂(M)=5M+9. This argument is independent of bank length and farther right tail.

The following checkpoints are on one unmodified run from standard blank. The verifier checks the complete support, including the future tape used for control, at all starts and exact returns.

| Enter tick | Head | Enter bank | Return tick | Return bank |
|---:|---:|---:|---:|---:|
| 24 | 6 | 5 | 58 | 9 |
| 102 | 8 | 9 | 156 | 13 |
| 156 | 10 | 13 | 230 | 17 |
| 230 | 12 | 17 | 324 | 21 |
| 460 | 14 | 21 | 574 | 25 |
| 574 | 16 | 25 | 708 | 29 |
| 708 | 18 | 29 | 862 | 33 |
| 862 | 20 | 33 | 1036 | 37 |
| 1036 | 22 | 37 | 1230 | 41 |

At tick 1230 the machine is D at 24, with support [−19,21] ∪ {25,26,27,28,29,31}. The next six instructions are D0, G1, D1, E0, C0, F0, at cells 24,25,26,25,24,23 respectively. F0 genuinely halts after writing the new mark 23. The terminal head is 24 and the terminal support is [−19,21] ∪ {23,24,25,27,28,29,31}. There are 48 terminal ones. In particular, this is not a sample of a growing or prepared trajectory. It only implements additive width-two calls on the native route; the higher recursion of the other table is not carried into this claim.

Run `python3 verify.py` in this directory. It uses only the Python standard library and verifies every literal step in the native result, the full bank, head and clock at all checkpoints, and the prepared theorem on a finite translated regression family. The unlimited-width statement itself follows from the local transition proof and induction above.
