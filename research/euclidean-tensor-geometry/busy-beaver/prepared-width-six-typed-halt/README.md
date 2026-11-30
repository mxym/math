# Prepared width-six call with a full width-four return and a typed halt

This is a **prepared-tape theorem**, not a Busy Beaver lower bound. One deterministic two-symbol, eight-state table starts with four marks, performs a complete width-six-to-width-four calculation with a genuine width-two child, and halts after **90 transitions with five ones**. On the standard all-zero tape the same table does not halt (even if the start state is renamed).

## Machine and input

The tape is two-sided, with coordinates in the integers. Each instruction gives the write bit, direction, and new state. `Z` is the separate halting state; its instruction writes and moves before stopping.

| State | Reads 0 | Reads 1 |
|---|---|---|
| A | `0RE` | `1LA` |
| B | `0LB` | `0RH` |
| C | `0LC` | `1RF` |
| D | `0RG` | `0LE` |
| E | `1LC` | `1RH` |
| F | `0LA` | `1RZ` |
| G | `0RD` | `0RB` |
| H | `1RD` | `1LD` |

Start in state G at coordinate 0 with ones at **−2, 0, 1, 9** and all other cells zero. More generally, arbitrary additional marks outside the closed interval [−3,9] are neither read nor changed, and the same 90-step trace inside that interval applies. The entire statement translates with the starting head.

At a positive D checkpoint, width is the number of zeros between the head and the nearest mark to its left. The *bank* is the contiguous run of ones ending at that nearest mark.

## Exact checkpoints

Here `D1` means state D reading 1, not a separate state. The table shows the entire set of marks for the input without exterior marks.

| Tick | State / read | Head | All 1s | Role |
|---:|---|---:|---|---|
| 0 | G1 | 0 | −2, 0, 1, 9 | Prepared start |
| 9 | D1 | 9 | −2, 2, 9 | Width 6, bank size 1 |
| 26 | D1 | 8 | −2, 2, 3, 8 | Width 4, bank size 2 |
| 57 | D1 | 3 | −2, 0, 3, 7 | Actual width-2 child, bank size 1 |
| 71 | D0 | 5 | −2, 0, 1, 2, 7 | Child returns; its bank has grown by 2 |
| 73 | D1 | 7 | −2, 0, 1, 2, 7 | Complete width-4 return; bank size 3 |
| 88 | C1 | −2 | −2, −1, 1, 2, 6 | Late guard probe |
| 89 | F1 | −1 | −2, −1, 1, 2, 6 | First, and only, halt instruction |
| 90 | Z | 0 | −2, −1, 1, 2, 6 | Halt with five ones |

The 90-step proof is a literal finite replay, with these additional checks to identify the mechanism:

- At the entrance, `G1, B1, H0` removes the two near-right marks at 0 and 1 and writes their single replacement at 2. The D/G zero pair then advances to the positive ticket at 9. The first outer scan reaches the original bank, adds the second mark at 3, and returns to the width-four marker.
- The width-four stage does not just cross a wide gap: its leftward recovery uses the older guard, moves a provisional mark to 0, and reaches a real positive D at 3. That child consumes the marked head, fills cells 1 and 2, and returns at 5. Two literal zero moves then restore the outer width-four checkpoint at 7 with bank [0,2] and the older guard still at −2.
- At C1 the new right probe preserves the bank mark. If its right neighbor is 0, `C1, F0, A1` reaches A one cell to the left with the entire tape unchanged, just as a direct `1LA` would. The five earlier C1 encounters, at ticks 16, 31, 42, 60, and 78, all have this right bit 0. The guard encounter at tick 88 instead has right bit 1 because E just created the mark at −1. This is the only path that takes F1, so the interior child cannot stop early.
- The only two B1 calls are at ticks 1 and 53, and both see a 0 to their right. They can use H0 as the positive writer, leaving F0 available for the probe. No result from a separate halter is used.

For the blank-tape claim, A, E, and F enter a virgin C0 left sweep in 2, 1, and 3 moves, respectively. B and C already sweep left on 0; D and G alternate to the right on 0; H writes one mark and enters the same right sweep in one move. All marks left by these approaches are behind the sweep. No blank run reaches Z.

This construction differs from the [earlier direct width-six preparation proof](https://github.com/mxym/math/tree/30d29204a237c48f60bb6d3e985790c185b6427e/research/euclidean-tensor-geometry/busy-beaver/prepared-direct-width-six-left-guard): here a marked G-side receipt first creates the width-six bank and ticket, and a right-neighbor probe at C separates the eventual halt from all interior returns. It claims only the stated prepared family.

Run `python3 verify.py` with standard Python and no dependencies. The verifier checks the exact inside trajectory, its read region, both control signatures, the standard blank approaches, and 384 translated and exterior-perturbed fixtures.
