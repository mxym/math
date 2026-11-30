# Blank tape width feedback by a preserved ticket run

**On standard all-zero input, this eight-state, two-symbol Turing machine does not halt.** It reaches a recurrent form at step 103; each full round transforms its effective width by `w ↦ floor(3w/2)+1`. No intermediate mark count is a halting score, and this is **not a Busy Beaver lower-bound improvement**.

Unlike the [parity rank relay](../blank-nonhalting-parity-rank-relay/README.md), this machine does not run a hierarchy of iterated bank transforms or retain a sparse trail of old receipts. It lengthens one uninterrupted ticket run while decreasing the gap width, then consumes the entire run to restore a wider gap. The terminal support of each phase is given below.

**Replay:** run `python3 verify.py` with the standard library. The checker runs individual transitions, not just the recurrence. It verifies 7,341 whole-tape local and round cases and replays ten full native rounds after the exact prefix. The infinite trajectory is established by induction, not by extrapolating a finite run.

## Table and configuration

Start in A at cell 0. All unspecified cells on the two-way infinite tape are 0. Each token writes its first symbol, moves left or right, and changes state. Z is a literal halt after writing and moving.

| State | reads 0 | reads 1 |
| --- | --- | --- |
| A | 1RC | 1RB |
| B | 1LF | 0RB |
| C | 0RG | 1RH |
| D | 1LC | 0RD |
| E | 1LH | 1LA |
| F | 0LH | 1RZ |
| G | 0RH | 1LF |
| H | 1LE | 1RD |

At a positive checkpoint, G is at `h`. The contiguous near bank has `m≥1` marks, beginning at `x=h-p-m`, followed by `p≥2` zeros and a contiguous ticket run from `h` through `f=h+r` for `r≥0`. Cell `f+1` is 0. We allow a far bank of `a≥0` contiguous marks ending at `x-2`; `x-1` is always 0. All other cells to the left are blank. The suffix beyond `f+1` is arbitrary and preserved by the rules. Intervals in this proof are inclusive.

| Incoming width | New head | New near bank | New width | New ticket interval | Steps |
| --- | ---: | --- | ---: | --- | ---: |
| even `p≥4` | `h-m` | `[x-a-1,x+1]` | `p-2` | `[h-m,f]` | `(2p+3)m+2` |
| odd `p≥3` | `h-1` | unchanged (far bank unchanged too) | `p-1` | `[h-1,f]` | `2p+3` |
| `p=2` | `f+1` | `[x-a-1,x+2]` | `m+r` | `{f+1}` | `8m+r+5` |

In both rows that replace the bank, the old far bank, if any, is part of the new contiguous bank. All intervals and unchanged cells in the table specify the whole tape.

## Derivation of the three rules

**Filling.** `G1 F0` preserves the first ticket and moves H to `h-2`. The alternating H/E walk fills `k=p-1` zeros and reaches the old near tip. If `p` is odd, `k` is even, so the tip is scanned by H. `H1` preserves it; D1 erases the `k` temporary marks. `D0` is then at `h-1`, paints it as a new ticket and moves left to a cleared zero, where `C0` returns to that new ticket. This costs `2+k+1+k+2=2p+3`, proving the odd row.

**Repeated passes for even width.** If `p` is even, E1 scans the old near tip and moves A one cell left, maintaining the work stripe. Suppose A scans one of the remaining old marks at `j`, with stripe top `b`. The `A1` instruction returns right to B; B1 erases the `k+1` consecutive ones at `j+1,…,b`, and B0 sets a ticket at `b+1`. `F0` starts H at `b-1`, one cell left of the previous starting point. Another `k` fills and E1 make the new A scan `j-1`. This preserves the stripe geometry and costs `2k+5`. These passes add contiguous tickets to the left of the original right list, without reading any of its cells. There are exactly `m-1` passes.

On the final pass A reads the separator `x-1`. It sets it to 1, and `C1 H1` preserve `x,x+1`. For `p≥4`, there are `k-1≥2` remaining temporary ones to erase. After their removal, `D0 C0` paint and enter the ticket at `h-m` (immediately adjacent to all the other tickets). Thus there are `m` new tickets in total. At the left edge the old far marks were neither read nor erased; only their separator was filled. The clock is
```text
(2+k+1) + (m-1)(2k+5) + 3+(k-1)+2 = (2p+3)m+2.
```

**Reload at width two.** Here `k=1`. After `A0 C1 H1`, no scratch remains to erase before D0. The painted cell is `x+2` and the backward neighbor still reads 1. This time `C1 H1` return right instead of using C0 to enter G. D1 is then at `x+3` and erases all `m+r` tickets through `f`, preserving `x+2` as the new near tip. `D0 C0` at the end paint and enter `f+1`; no farther cell is read. The clock to reach the backward C1 is `7m+1); the remainder costs `m+r+4`. The new gap between `x+2` and `f+1` is exactly `m+r`.

## Complete feedback with no external seed

Use the subfamily with no far bank, `m=4`, even `p=2k≥4` and `r∈{0,1}`, all cells beyond `f` blank. Put `w=p+r`. The `k-1` even-width high calls leave `m=3,p=2`, having added `4+3(k-2)=3k-2` consecutive tickets. The reload advances the right edge (f) by one, produces a new bank of four, and sets the gap to `w'=3k+1+r`. The cost so far is
```text
(16k+14) + sum(12j+11 for j=2,...,k-1) + (3k+27+r)
= 6k²+24k+7+r.
```
When `w'` is odd, an odd-width move of cost `2w'+3` reduces the gap to `w'-1` and leaves a second ticket instead. Therefore the subfamily closes, its effective width obeys `w'=floor(3w/2)+1`, and its right frontier advances by exactly 1 per round. The left bank consists of exactly four marks and is uniquely positioned by the new head and gap. The recurrence grows at least geometrically with the number of rounds.

The following prefix starts in A on the compulsory all-zero tape. Ranges give the entire marked support.

| Time | G head | Support |
| ---: | ---: | --- |
| 2 | 2 | `{0}` |
| 14 | 4 | `[-1,1] ∪ {4}` |
| 43 | 5 | `[-2,1] ∪ {5}` |
| 52 | 4 | `[-2,1] ∪ [4,5]` |
| 90 | 6 | `[-3,0] ∪ {6}` |
| 103 | 5 | `[-3,0] ∪ [5,6]` |

The first two instructions are `A0 C0`. Next, `G0 H0 E0 H0 E1 A0 C1 H1 D1 D1 D0 C0` establishes the positive checkpoint at time 14. The later rows use in order the width-two, odd, width-two, and odd rules above, with respective costs 29, 9, 38, and 13. At time 103, `m=4,p=4,r=1`, so the round induction begins. In particular, the true F1 halt is not used: the subsequent positive calls have gap at least two, and every F0 on a packing pass sees a cell just erased by B1. This certifies nonhalting. It neither gives a terminating outer controller nor asserts any record.
