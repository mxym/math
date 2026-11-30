# A native parity-gated width-four Busy Beaver machine

A single deterministic two-symbol, eight-state machine starts on the standard two-way all-zero tape and halts after **5,297 transitions**, with **107 cells containing 1**. Its standard orbit runs two full width-four batches with respective input banks of 13 and 38 ones, and exactly 27 width-two child calls inside those batches. The stopping rule on a larger class of prepared inputs is an exact 2-adic countdown. This is a structural result, not an improvement to the published Busy Beaver bounds.

## Frozen transition table

Start in state C at cell 0; Z is the halt state. For the convention requiring the start state to be named A, exchange the names A and C throughout the machine, including transition destinations. Halt writes and moves before entering Z; Z has no outgoing transitions. Rows are in A–H order and columns are for reading 0 and 1.

| State | 0 | 1 |
| --- | --- | --- |
| A | 1LB | 1LA |
| B | 1LH | 1LC |
| C | 1LF | 1LC |
| D | 0RG | 0LE |
| E | 1LC | 1RH |
| F | 0LA | 1LA |
| G | 1RE | 0RD |
| H | 1RD | 1RZ |

At a width-p entry, D scans a marked cell h. The M consecutive bank marks immediately to its left are at h-p-M through h-p-1, separated from h by p zeroes. In the claims below the unused area to the left is blank up to the minimum head coordinate; arbitrary data strictly farther left are harmless. Right tails are retained except for the active bits explicitly used in a macro.

## The width-two child toggles parity

Let the active bits be 11 at h,h+1 and let x=h-2-M. D1,E0,C0 erase h and stamp h-1,h-2. F1 followed by A1 scans the M old marks leftward without changing them. At x-1 the three transitions A0,B0,H0 mark x-1,x-2,x-3 and return to D at x-2. This takes M+6 moves.

On the now consecutive M+4 marks at x-2 through h-1, each triple D1,E1,H0 erases and immediately restores the head mark and advances D by one cell, because the cell to its left is marked. Hence at D(h), the bank is h-M-5 through h-1. The two moves D0,G1 clear the second program mark and enter D(h+2). The new bank size is M+5, for **either input parity**, and the exact clock is 4M+20. No cell below h-M-5 is read.

If the active bits are instead 10 and h+2,h+3 are both marked, the same arithmetic reaches D(h). The last actions D0,G0,E1,H1 enter Z at h+4. They preserve the entire bank and mark h+1 as well, without reading beyond h+3. This clock is 4M+22. In particular the terminal H1 is never invoked by the ordinary staple: E1 in a staple moves back to a cell D1 has just cleared.

## Width four and the countdown

Start a width-four batch at h with M≥1 and x=h-4-M. The steps D1,E0,C0,F0,A0,B1 leave stamps at h-2,h-1 and h-4, and C1 scans the rest of the old bank leftward. At the first blank x-1, C0,F0,A0,B0,H0 write x-1 and the block x-5 through x-3. Two ordinary three-step staples on x-4,x-3 followed by D0,G1 remove x-1 and leave D at x. The exact setup takes M+18 moves and yields width two with bank size 3. The positive stripe from x to h-4 has M+1 marks, followed by a zero and the two original stamps.

- **Odd M.** Put k=(M+1)/2. There are k ordinary width-two calls with input masses 3+5j for j=0,…,k-1. D then reads zero at h-3, and D0,G1 remove the first stamp. The next width-four entry is at h-1 with bank M'=(5M+11)/2, ending at h-6. The clock is M+20+10k²+22k.
- **Even M.** Put k=M/2+1. The first k-1 width-two calls are ordinary; the last is the 10 variant with the two stamps as its terminal tail. It halts at h, with bank size 3+5k ending at h-5 and three additional marks at h-3,h-2,h-1. The clock is again M+20+10k²+22k.

The leftmost coordinate used in a batch is x-5-3k: setup makes its seed at x-5 and each width-two child extends the bank three cells farther left. The rest of the tape is never read.

An odd round replaces Y=3M+11 by 5Y/2. The bank is odd exactly when Y is even, so the machine performs exactly v₂(3M+11) odd rounds before the final even round. This proves finite stopping for every prepared width-four entry in the specified domain and gives exact clock and score by summation. It does not imply a comparable score from the all-zero tape without checking that trajectory separately.

## All-zero trajectory

| Tick | State and head | Bank or complete marked support |
| ---: | --- | --- |
| 0 | C at 0 | all zero |
| 36 | D at -4 | width-two bank [-9,-7], active 11 |
| 68 | D at -2 | width-two bank [-12,-5], active 11 |
| 120 | D at 0 | [-15,-3] and {1,2,3} |
| 122 | D at 2 | [-15,-3] and {2,3}: width four, mass 13 |
| 799 | D at 1 | [-41,-4] and {1,3}: width four, mass 38 |
| 5297 | Z at 1 | [-106,-4] and {-2,-1,0,3} |

The setup through tick 36 is checked by literal execution. The two initial width-two calls take 32 and 52 steps. The two width-four clocks are 677 and 4,498; they use seven and twenty actual width-two calls respectively. The final interval has 103 ones and the four remaining marks give a score of 107.

Run `python3 verify.py` for the all-zero run, checkpoints for each nested child, 264 translated batch tests, and 16 whole prepared-orbit replays. The checker uses a set of integer cell coordinates and the frozen literal transitions. This table uses a different high gate and stopping mechanism from the repository's earlier [retained-pair width-four halter](../native-retained-pair-width-four-halt/).
