# A single-ticket renewal of native even-rank recursion
 
**From the standard all-zero tape, this eight-state, two-symbol machine does not halt.** It repeatedly completes a strong finite call, advances its rank, and writes the next single ticket. No tape population in this proof is a halting score; neither BB(8) lower bound is improved.
 
Unlike the [parity rank relay](../blank-nonhalting-parity-rank-relay/README.md), this machine uses no mass-to-rank conversion or accumulation of sparse receipts. Its one-ticket controller advances the recursion rank by exactly two while keeping the computed bank intact. Unlike [the ticket-run width feedback](../blank-preserved-ticket-run-feedback/README.md), every ordinary round here evaluates a full nested hierarchy.

**Replay:** `python3 verify.py` (standard library).

Rows A through H, symbol 0 then 1. Each instruction writes, moves, and enters the next state:
 
```
1RG1RB_0LE0RB_1LB0LD_1RA0RG_0LF1RH_1LF1LA_1LC0RD_1RG1RZ
```
 
In this encoding a positive call reads **0**; the ordinary paired return is **11**. On a ready G at head h, the bank of m≥1 ones occupies [x,h-p-1], x=h−p−m, where p≥2 is even. The ordinary prepared positive has arbitrary suffix beyond h. A **single-ticket checkpoint** means precisely one additionally marked cell h+1 and no farther marks; its first two physical bits are 01. The entire left exterior beyond the contiguous bank is blank. Start state A and coordinate zero on the all-zero tape are standard.
 
## Ordinary recursion, never using the single-ticket controller
 
At width 2, `G0 C0 B0 E1 H0 G1 D1` appends a new bank mark at h−2, clears two advance reserves, and gets G h+1 at the same width. This is 7 moves. H0 actually enters G on a paired return.
 
At even p≥4, `G0 C0 B0 E0` writes 1 at h and h−1, then places F at h−4. Let k=p−3. After k F0 marks and F1, A tests for another old bank mark left of the tip. On a nonfinal pass A1 goes one right B, B1 erases k+1 marks, B0 leaves a child 0 and E0 sends F one cell farther left. The k refill steps and F1 put A one cell farther left than before, with identical stripe dimensions. Cost 2k+5 per pass. On the final pass A0 writes x−1 then takes G to the old leftmost mark x. G1/D1 erase all k+1 old/scratch marks; that count is even, so they end in G on the first 0. This raw intermediate configuration has a singleton at x−1, head h−m−2, gap p−2, and contiguous control word `0^(m+1)11` through h. Its exact clock is (2p−1)m+2. No instruction in a raw call reads right of h.
 
Induction gives a complete positive call at G h+1 with original width p, bank size (F_p(m)), old tail unchanged, and clock (	au_p(m)):
 
```text
F_2(m) = m+1,                   tau_2(m) = 7
a_0 = 1, a_(i+1)=F_(p−2)(a_i), F_p(m) = a_(m+1)
tau_p(m) = (2p−1)m+4 + sum(tau_(p−2)(a_i), i=0..m).
```
 
Ordinary completion consumes the final 11 as G1,D1. In particular D0 is never used by any internal call; neither are C1 or H1. For s≥3, (F_{2s}(m)+3=2\uparrow^{s-3}(m+3)), with no up-arrows denoting doubling; this follows by conjugating by m+3 and inducting on s.
 
## The single-ticket code renews itself only outside the recursion
 
At a single-ticket checkpoint the complete positive returns G h+1 on its single 1, with the whole computed bank still present and ending at h−p. G1 then clears that isolated bit and reads a 0 in D, distinguishing it from an internal two-bit return. The six instructions at positions h+1,h+2,h+3,h+4,h+3,h+2 are
 
```text
G1 D0 A0 G0 C1 D1
```
 
D0/A0/G0 first write three adjacent ones, C1/D1 remove the first two, and G ends at h+3 on a zero. In the complete tape only the old bank and the new 1 at h+4 remain. This is exactly the same checkpoint at width p+2 and bank size F_p(m). It does not read or modify the bank. Each full round takes tau_p(m)+6 moves. This proves indivisible same-table recursion and renewal, not a splice between warmed runs.
 
## Native trajectory, and why it does not halt
 
From standard A, the first 11 moves are `A0 G0 C1 D0 A0 G1 D0 A0 G0 C1 D1`. They are independently checked by literal simulation. At time 11 it reaches G at h=3 with marked support {-1,0,4}: p=2,m=2, actual physical word 01. The next checkpoints have time/head/width/bank (24,6,4,3), (83,9,6,5), (718,12,8,13). Above that, complete finite recursions followed by the six-step renewal continue indefinitely.
 
The literal H1=Z does not provide a usable late exit. The only ordinary transition entering H is E1, and the only transition entering E is B0, which just left its own cell zero. E1 returns H to precisely that zero. So H1 cannot be reached even by replacing the right suffix while keeping this transition table (unless starting in H on a one). A genuinely reachable late exit must change the control flow rather than simply place another prepared flag. The independent replay exercises the prefix, the first three completed rounds, full parameterized returns, and 1,128 whole-tape arithmetic or renewal cases. No priority claim.
