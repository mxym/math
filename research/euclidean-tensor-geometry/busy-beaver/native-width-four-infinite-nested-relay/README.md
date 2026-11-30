# A blank-start eight-state nested relay with an infinite orbit

From the standard all-zero tape, this eight-state two-symbol machine makes its own right-hand ticket, enters width four, executes and returns from a genuine width-two subcall, and then runs forever. **It does not halt and gives no Busy Beaver lower bound.** The arithmetic core uses only six states; folding two earlier return roles together leaves both other states for writing the ticket from blank. Width counts blank cells between the seed and the active right ticket; a visible gap without a subsequent positive read would not count here.

## Transition table and blank entry

A triplet gives the written bit, the move direction, and the next state. The standard start is state A at coordinate 0 on the two-way all-zero tape:

    A  1RD 0LD
    B  0LH 0LB
    C  0LC 1LF
    D  1LA 0LB
    E  1LC 1RH
    F  0RE 1LF
    G  0RG 0LE
    H  1RG 1LB

For the proof only, interchange A and F, so the cold helpers are D and F, the arithmetic states are A/B/C/E/G/H, and the start is called F. Write `G1(h)` for state G at head h reading 1, not for an executed step. The exact eight-step blank prefix is:

| Tick | State | Head | All marked positions |
|--:|:--|--:|:--|
| 0 | F | 0 | ∅ |
| 1 | D | 1 | 0 |
| 2 | F | 0 | 0, 1 |
| 3 | D | −1 | 1 |
| 4 | F | −2 | −1, 1 |
| 5 | D | −1 | −2, −1, 1 |
| 6 | B | −2 | −2, 1 |
| 7 | B | −3 | 1 |
| 8 | H | −4 | 1 |

There is only one mark at tick 8. Its distance from the head is five. The first right scan really reads that ticket at tick 13, and the subsequent arithmetic never uses either cold helper.

## Six-state arithmetic

The earlier [seven-state prepared relay](https://github.com/mxym/math/tree/8d78e4820d8a490a053da2126554e5d5439837f7/research/euclidean-tensor-geometry/busy-beaver/prepared-seven-state-nested-halter) has B reading 1 clear a mark and move left into F. At the two arithmetic borrows this landing cell is blank. Its F reading 0 leaves the cell blank and moves left into H. Thus these steps can instead run B reading 1, then B reading 0, then H at the original destination, without introducing a new state or a clock step. This uses B already in the kernel. It does **not** retain the earlier prepared left-guard halt: B reading 0 now has the arithmetic meaning, freeing the entire F row in addition to D.

For completeness, start the recompiled core at H, head 0, with exactly one mark at p+1, where p ≥ 3. The six checkpoints below follow from the literal transition table. The last column gives the whole tape support; intermediate scans only go between the described marks.

| Tick since H entry | State and head | Marked cells |
|:--|:--|:--|
| p+1 | G1(p+1) | 0, p+1 |
| 3p+4 | G1(p) | 0, 1, p |
| 4p+13 | G1(1), the width-two child | −2, 1, p−1 |
| 4p+23 | G0(1), child completed | −2, −1, 0, p−1 |
| 5p+21 | G1(p−1), outer ticket recovered | −2, −1, 0, p−1 |
| 6p+31 | G1(−1) | −4, −1, 0, p−2 |

To see the clocks, H stamps 0 and G scans right. The first G1 erases p+1 and E stamps p. C scans left to the bank at 0; A scans left off the bank, E returns to the bank, and H adds mark 1. The second G1 shifts the right mark from p to p−1, and the same left scan now meets the bank 0,1. H reads 1 at 1, B erases 0, and B reads the blank at −1 and sends H to −2. H stamps −2, and G crosses the two blanks −1,0 to the child ticket 1. The child's ten executed slots are `G1 E0 C0 C1 A0 E1 H0 G1 E1 H0`. In particular it consumes the mark at 1 and returns with newly marked −1 and 0. The next p−2 rightward zero steps reach p−1. Its outer return stamps p−2; the left scan meets 0 and A reaches the leftmost bank mark −2. The final H1 at −1 deletes that mark via B1, B0 crosses −3, H stamps −4, and three G0 steps return to G1 at −1. These are legal also for p=3, when the surviving marks at 1 and p−1 are distinct.

For the native machine, p=4 and the origin in this table is physical −4. The width-two child starts at physical head −3 on tick 37 and returns at the same head, reading zero rather than one, on tick 47. The outer process reaches the next positive ticket on tick 49. In particular the children are neither prepared externally nor just inferred from a gap on the tape.

## Exact infinite continuation

Let C(h,R) denote G at head h with marked set {h−3,h,h+1} ∪ R, where the arbitrary finite tail R is a subset of [h+2,∞). Starting with C(0,∅), the 24 executed slots are:

    G1 E0 C0 C1 A0 E1 H0 G1 E1 H0 G0 G1
    E0 C1 A1 A1 A0 E1 H1 B1 B0 H0 G0 G0

Their scanned coordinates are, in the same order:

    0 -1 -2 -3 -4 -3 -2 -1 -2 -1 0 1
    0 -1 -2 -3 -4 -3 -2 -3 -4 -5 -4 -3

The result is G at −2 with support {−5,−2,−1,0}. The trace never reads or writes to the right of 1, so it remains valid with arbitrary R starting at +2. Translating all coordinates gives the exact recurrence

    C(h,R) → in 24 steps → C(h−2,R ∪ {h}).

At native tick 63 the configuration is C(−5,{−2}). The recurrence proves an infinite orbit, with one more marked cell after every period. This is an in-run mark count, not a terminal score.

## A distinguished return, not an implemented halt

The immediate right neighbors of the first six G1 inputs, at ticks 13, 24, 37, 44, 49 and 63, are respectively `0 0 0 0 0 1`. A right probe that restored the original action on 0 and halted on 1 would distinguish the first complete return. That gate is **not** in the table above; all sixteen slots of this table have already run by tick 31. In particular replacing one slot by a halt cannot keep the original nested prefix and halt only at that return.

## Replay

Run `python3 verify.py` using Python 3 with no extra packages. It checks the standard A-start trace, translates to the proof names, checks every listed native checkpoint and the typed return, checks 126 warm widths, and verifies the 24-step locality and recurrence, with 768 translated right-tail tests. The locality proof, not a simulation cutoff, gives the infinite conclusion.
