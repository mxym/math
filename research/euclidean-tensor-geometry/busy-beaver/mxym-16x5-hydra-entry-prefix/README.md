# A blank-tape 16-state, 5-symbol prefix to an exact Hydra entry

Machine and proposed construction: **mxym**. Earlier 15-state core: **Loader3229**, in the [BusyBeaverWiki Champions table](https://wiki.bbchallenge.org/wiki/Champions). This note certifies a **finite prefix** of mxym's machine, not a Busy Beaver lower bound.

From state A on the all-zero tape, the machine reaches exactly

```
step         20,253:  1^141 [B3] 1^45 4
step     84,991,403:  1^273 [B3] 1 2^9086 4
step 46,020,070,390:  1^275 [B3] 2^2489837 4 2^9086
```

Outside each displayed word the tape is zero. Thus the final checkpoint contains precisely **2,499,200** nonzero tape symbols at that moment. It is **not** a halting configuration. We do not identify the final Busy Beaver score or claim the orbit eventually halts. A long finite prefix does not, on its own, imply a lower bound for the halting Busy Beaver function.

## The machine

Rows below give states A through P; columns are read symbols 0 through 4. Each instruction writes, moves, then changes state. Z denotes the explicit halt state.

```
1RI3RM1LE2RL0LK
1RZ1RB2LC4RP4RB
0LI4RC2RC3RC2RC
1LE1RD2RD3RD3LN
3LP1LE2LE3LE3RG
0LG1RF2RF3RF2RH
0RI0LH4LD3RI4LB
2LP1LH2LH3LH4RM
3RJ1RP0LP0LI3RC
4LL1RJ2RJ3RJ0RJ
2LL2RA2RK3RK4RK
2RO3RO2LL3LL4LL
3LL1LG2RM3RM4RM
1RB1LN2LN3LN1LO
1RB4RJ0RK1RM4LN
3LN3RO0RF0RD1LN
```

Use the literal table here or in the verifier (in particular B3 = 4RP and I1 = 1RP). The new boot state is A and the baseline's original A is renamed P. The formerly unused core slots assigned in this table are B4, E4, G4, I1, I4 and K1. These six slots and state A play **no role in either expansion lemma**. We assert no such isolation after the final checkpoint.

## Two expansion lemmas

Write `[B3]` for B scanning a 3. Let `U(n,k,m) = 1^n [B3] 1^k 2^m 4`, with blank tape outside. Direct interpretation for 20,253 transitions gives U(141,45,0). We prove:

1. For n ≥ 1, k ≥ 2 and m ≥ 0, U(n,k,m) reaches U(n+3,k−1,n+m+1).
2. For n ≥ 0 and m ≥ 0, U(n,1,m) reaches `1^(n+2) [B3] 2^((n+1)(m+1)−1) 4 2^m`.

**The copy sweep.** Suppose O scans a 2 immediately followed by a word `T` of 2s and 4s and then a blank. O2 makes a zero hole and sends K right. K preserves `T`, K0 writes 2 at the old blank, L preserves `T` on the way back and L0 restores the hole to 2. O is now one cell to the right of its original position. Consequently, starting just before `2^m 4`, m such applications take O to that 4 and place `2^m` after it. For application i = 0,…,m−1, T consists of m−1−i twos, a four, and i twos. Both traversals have length m, so the cost is m(2m+3).

**The common expansion loop.** Suppose O scans the rightmost unconsumed 1 of the left bank and the word to its right is `1^j 3 V 2^s 4 2^m`, where V is empty or a run of 1s. O1 writes a 4 as a return marker and sends J right. J preserves the 1s, the 3, and any 2s, except that the old 4 becomes zero (J4). At the first blank J0 writes a new 4. L traverses the last m twos to the left, then L0 fills the hole with 2 and dispatches O to its right. The final portion is now `2^m 4`, with blank tape after it. The copy sweep puts another `2^m` after this new 4. O4 sends N left; N preserves the whole main word of 1s, 2s and 3 until the former left return marker. N4 changes that marker to 1 and places O one cell further left. Thus j increases by one, s increases by m+1, and the terminal `4 2^m` is restored. If O now scans a blank, O0 writes 1 and B traverses the 1s to the marked 3.

**Lemma 2.** B3 and P1 change the start to `1^n 4 3 [O]2^m 4`. Apply the copy sweep. O4 and N's left sweep change the left 4 to 1, so the loop starts on the rightmost of n unconsumed ones with j=1, V empty, s=m. After n expansions, s=m+n(m+1). The O0/B1 exit gives n+2 left ones. This includes n=0 and m=0.

**Lemma 1.** The first B3/P1/O1 changes the first three indicated cells into `4 3 4`. J moves over `1^(k−2) 2^m`, J4 removes its terminal 4, J0 writes a 4 in the next blank, and L0 fills the old position with 2. O4 and N's sweep write 1 over the inner left marker, leaving O on the intervening 3. The fixed instruction word `O3 M1 G1 H4 M0 L4 L1 O4 N3`, followed by `N1^(n−1) N0 B1^(n−1)`, reaches

```
1^n [B3] 4 3 1^(k−1) 2^(m+1) 4 .
```

B3/P4/N4 now sets up the common expansion loop at the rightmost of n old ones, with j=2, V=`1^(k−1)`, s=m+1, and **zero** twos after the final 4. Each expansion therefore adds one to s, not m+1 from the input. The O0/B1 exit yields the claimed U(n+3,k−1,n+m+1).

## Reconstruction and limits

The verifier directly replays the blank boot, records exact transition multiplicities from the sweep proof, tests the predicted full tape, head, state, clock and per-slot multiplicities against literal simulation on **252** standalone configurations, and then sums the clocks on the real route. Run `python3 verify.py` (Python 3 standard library). The large case is a proof-backed macro replay, not a claim to simulate 46 billion individual steps or test the entire later orbit.

Applying Lemma 1 forty-four times produces (273,1,9086). Lemma 2 gives (273+1)(9086+1)−1 = 2,489,837. To go further, one would need a semantics for the subsequent mixed words, a termination argument, and a separately calibrated lower bound for both runtime and final nonzero count if both are claimed. No such statement is presumed here.
