# Exact finite 2-adic ticket feedback with a native two-round computation

**One eight-state, two-symbol table** on standard all-zero input executes two full growth rounds, then truly halts after 86 steps with 9 ones. This does not improve either Busy Beaver lower bound. The point is the proved finite clock on every prepared ticket length, and that its growth and its stop are both executed on the same native trajectory. It does not use the table or continuation from the separate [blank infinite width feedback](../blank-preserved-ticket-run-feedback/README.md).

Use the state names A,…,H and start in A at head zero. Each instruction writes its first symbol, moves one cell, then enters the last state, with Z the halt after the move. All nonlisted cells are zero.

| State | reads 0 | reads 1 |
| --- | --- | --- |
| A | 1RB | 1RD |
| B | 1LF | 0RB |
| C | 0LE | 1RA |
| D | 1LC | 0RD |
| E | 1LH | 1LG |
| F | 0LE | 0LG |
| G | 1RC | 1RB |
| H | 1LE | 1RZ |

A **ready** input `K(b,L)` has state A scanning zero at `b-1`, two left marks at `b-3,b-2`, and a block of `L≥1` work tickets at `b,…,b+L-1`. All other cells are zero. Put `f=b+L-1`.

* If `L=2j+1` is odd, the complete growth round costs `6j²+23j+17`, advances the right edge to `f+1`, and replaces `L` by `3j+3`. The precise result is `K(f+2-(3j+3),3j+3)`.
* If `L` is even, the machine halts in `2L+3` moves, with head `b`. The final marked support is `[b-3,f-1] ∪ {f+1}`, with `L+3` ones. Although the same scan initially clears the original tickets, **the halt comes after marking every cell of the parity strip**. The final content includes the whole accumulated mass.

The centered length `X=L+3` is positive. Each growth round when `X` is even makes `X'=3X/2`. It decreases the exponent of 2 exactly once, and cannot reach the stopping branch earlier; once `X` is odd, the next phase is the actual H1 halt. Thus there are exactly `t=ν₂(L+3)` complete growth rounds, with final score `3^t(L+3)/2^t`. The exact total clock is the sum of the explicit growth clocks plus the final `2L+3` on the reached even length. In particular this is not an Ackermann-like seed generator: the score is at most `(L+3)^log₂3`, and the full clock is quadratic in final centered length by the geometric sum. To approach a larger Busy Beaver comparison, a separate high-growth mechanism would have to be compiled into the same table rather than supplied as a prepared seed.

## Proof of the growth and terminal rules

At a ready input `A0` fills the left separator `b-1`, joining it to the two old marks. `B1` clears all L tickets. Then `B0` at `f+1` leaves a new ticket there and `F0` starts the E/H alternating fill at `f-1`. It fills exactly `L-1` zeros down through `b`. When L is even this is an odd number of fills, and H1 reads the joined near tip `b-1`; it writes 1 and halts with the support and time asserted. When L is odd, E1 instead reads the near tip, with an already refilled stripe and the newly created ticket just to the right of the cleared cell.

For the odd branch, here is the reusable exact subroutine, which also proves no hidden H1 or F1 earlier in the growth phase. At its entrance C scans the first zero immediately left of a positive ticket `d`. The near bank of length `m≥1` starts at `x=d-p-m`, with odd gap width `p≥1`, and the existing right ticket tail is arbitrary. We may have a far bank of length `a≥0` ending at `x-2`, separated by the zero at `x-1`.

* For `p≥3`, C0 starts E at `d-2`; E/H fill `k=p-1` zeros and land on the old near tip in E1. This enters G at one cell left, on either a near-bank mark or its left zero separator. A nonfinal `G1` lets B erase `k+1` marks to its right, then B0 writes a fresh right ticket. F0 reads the rightmost erased zero and starts E one cell farther left than on the preceding pass. E/H refill exactly k zeros, E1 sends G one cell farther left, and the pass costs `2k+5`. Both the addressed old mark and the stripe top shift left by one, so the number of passes is exactly `m-1`. On the final `G0`, `C1 A1` preserve two adjacent marks, D removes the remaining `k-1` scratches, and D0 produces one more ticket and returns C. The contiguous near bank is now `[x-a-1,x+1]`, the gap width is `p-2`, and the first ticket has moved from d to `d-m` without any change to the old tail. The clock is `(k+2)+(m-1)(2k+5)+(k+3)=(2p+3)m`.
* At `p=1`, the same E1/G route and `m-1` passes work with `k=0` (the retimed E immediately reads a near mark). The last G0 fills `x-1`, C1 leaves `x`, but now the next A sees the **unfilled** zero `x+1`. This is exactly the next ready-state test, not continued warm arithmetic. The new bank ends at x, leaving the one separator `x+1`; the ticket at `x+2` is guaranteed: if `m=1` it is the incoming ticket, and otherwise it is the last ticket recorded during a nonfinal pass. There are exactly `m-1` new tickets overall, and the clock to that A0 configuration is `5m-1`.

For L odd, after the initial ready scan the state at E is that of the subroutine with `d=f+1`, `p=L`, and `m=3,a=0`. This initial scan has taken `L+3) moves, replacing the subroutine's first C0 move (subtract 1 when adding its clocks). Each of the j high passes has near bank size 3 and adds three tickets; the last width-one subroutine adds two, on top of the original fresh ticket at `f+1`. Thus the new total is `3j+3`, and the clock is `L+2+Σ_{i=1}^j 3(4i+5)+14=6j²+23j+17`. All required moves inside this induction are on the same table and stop exactly at the next prepared A0, with no incidental halt.

## Standard empty orbit

From actual blank A, literal moves at positions `0,1,0,-1,0,-1,-2,-1` execute `A0 B0 F1 G0 C0 E1 G0 C1`. After 8 moves the complete support is `{-2,-1,1}` and the head is A at 0: exactly `K(1,1)`. It takes 17 moves to `K(0,3)`, then 46 to `K(-2,6)`. The final 15 moves yield Z at `-2`, with support `[-5,2] ∪ {4}`, 86 total and 9 ones.

**Replay:** `python3 verify.py` uses only the Python standard library. It checks 1,169 whole-tape cases, the literal blank prefix and the two native growth rounds. The universal result uses the proof above, not a sampled absence of nontermination. The timer here is the 2-adic valuation of the centered length; the separate [finite self-written clock](../finite-self-written-clock/README.md) counts by consuming isolated marks instead.
