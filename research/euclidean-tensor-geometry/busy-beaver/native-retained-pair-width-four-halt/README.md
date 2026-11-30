# Native width-four computation and halt: 1,873 steps and 57 ones

One eight-state two-symbol machine starts on the standard all-zero tape, completes a width-four computation with **twelve full width-two children**, and genuinely halts at **1,873 literal steps with 57 terminal ones**. This is a new mechanism checkpoint in this repository, not an improvement to a published Busy Beaver lower bound.

## Machine and conventions

Each entry gives the symbol written, the direction of the move, and the next state. The tape is two-sided. Z is terminal, and its final instruction is included in the clock. Start in D on cell 0; a state relabeling makes D the usual start state A.

| State | Read 0 | Read 1 |
|---|---|---|
| A | 1LB | 1LF |
| B | 1RD | 1LH |
| C | 1LF | 1RZ |
| D | 0RG | 0LE |
| E | 1LC | 1RB |
| F | 0LH | 1LA |
| G | 1RC | 0RD |
| H | 0LB | 1LH |

At a prepared D input, the head h reads a positive body `11` and the left bank is a single interval of M actual ones on [h−p−M,h−p−1]. The p intervening cells are zero and there are no other marks to the left of h. In the width-four terminal theorem below, the actual second bit can also be zero. Farther right cells are arbitrary and untouched by each claimed macro.

## Width zero and two

At width zero, the two three-step D1/E1/B0 staples restore the two input ones and add them to the dense bank, advancing D to h+2. Thus F₀(M)=M+2 and T₀(M)=6.

At width two, D1 erases h and E0/C0 write a pair in the two empty cells h−2,h−1. The old bank now lies directly against the stamped pair. F1/A1 walk left past all old pairs, preserving the pairs as actual future positive code instead of burning and reprinting them. We assume odd M. At the bottom singleton x, A0 writes at x−1 and B0 at x−2; two single-cell staples then pass x−1 and x without changing them. This steps into D at x+1 with seed3. In total (M+1)/2 true width-zero children act on the old retained words and the stamped pair. D0/G1 clear the original parent `01` and return to D at h+2 with width two. Consequently
```
F₂(M) = M + 4
T₂(M) = 4M + 16.
```
This uses only ten of the sixteen read slots. Their proof does not assume the later cold or terminal behavior.

## Width four: the same table genuinely terminates after the work

Let M=2m+1≥3. D1/E0/C0 generate the same stamp; the next two cells the head crosses to the left are now genuinely zero. F0/H0 move left to B on the old bank top. B1 enters H over the rest of the bank, and H1 scans left all the way to the first blank beyond the bottom singleton x=h−4−M. No old pairs are changed by this scan. At this left blank, H0 has the same useful action as it had at the second scratch zero: it moves left into B. B0 writes the new seed at x−2, D0 crosses x−1, and G1 clears old singleton x. Thus D at x+1 has seed size one and precisely two genuine zero cells x−1,x before its first retained positive pair. This compiles, rather than assumes, the higher phase.

There are exactly m genuine `11` pairs from x+1 to h−5. They are all width-two calls and their bank sizes before entry are 1+4i for 0≤i<m. After the batch, the bank has **2M−1 ones on [h−2M−5,h−7]**. State D is at h−4, looking at the true ending `00`. D0 advances to G0, which writes a single mark at h−3 and advances to C at the real outer stamp h−2. C1 then genuinely stops, preserving the whole computed bank. This C1 is not needed by the low-level printer: the latter's C0 occupies an empty cell. When G0 is used by the actual cold prefix on a virgin continuation, it instead reaches C0.

The phase disjointness and arithmetic are independent of the input's second bit, which remains unchanged beyond the terminal head. More explicitly, the entire time is 5 initial steps, M+4 left-scan/seed steps, the m child clocks, and three final steps:
```
T₄(M) = 5 + (M+4) + sum_{i=0}^{m-1} (4(1+4i)+16) + 3
      = 2M² + 3M + 8.
```
The final head is h−1. Besides the completed bank and the untouched tail, the only terminal marks are h−3,h−2,h−1. This is a width-four terminal mechanism, not a claim for larger widths.

## Standard blank run, no external guard

The finite cold trajectory makes the first valid width-two batch at tick 28. Its three calls use heads 0,2,4 and increase the bank from 1 to 13. At tick 178 there is a new bank of size one at cell −11, with six positive pairs on [−8,3]; farther bits [5,11] are marked. The six calls finish at tick 538. Then one ordinary `01` is removed, bringing D to cell 6 at tick 540.

At tick 540 the **complete** support is [−23,1] ∪ [6,11]. Thus there is a genuine width-four positive with bank 25 and, after its four-width compiler brings D to −22 at tick 574, twelve full width-two calls. At tick 1870 D reaches cell 2 with the complete 49-mark bank [−49,−1]. The following visible suffix is `00` and then the stamped 1 at cell 4. D0, G0, C1 make the only halt, at tick 1873. Final head 5, full support
```
[-49,-1] ∪ {3,4,5,7,8,9,10,11}
```
and **57 terminal marks**.

Run `python3 verify.py`. It checks the whole literal blank trajectory, every width-two start and return in all three batches, all warm/hot boundaries including the true halt, and translated tests of the prepared formulas. The equations for arbitrary admissible M are established by the transition arguments above, not by the finite tests.
