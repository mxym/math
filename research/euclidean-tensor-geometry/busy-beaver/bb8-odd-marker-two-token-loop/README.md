# An odd-marker diagonal loop with a finite two-token queue

**Research by mxym, December 2026. This standard eight-state binary machine does not halt. It is not a Busy Beaver lower bound.** Starting in A on a two-way all-zero tape, it generates genuine successively higher Ackermann ranks. Between diagonals it consumes two tokens at a time from a finite physical queue and then resets from the last token, with no supplied input. The blank orbit passes a tape population above Graham's number. The table also contains a real `C1=1RZ` instruction, but the proof below shows that the orbit never executes it.

```text
1RC1RA_1LA0RD_0RG1RZ_1LC0RH_0LF1LE_1RB1LF_0LE0LG_1LG1RA
```

[Machine](machine.txt) · [Checker](verify.py). Run `python3 verify.py`. The checker is a literal native simulator, not an evaluation of the giant registers. It checks 9 short films, 8 framed instances of the last-token reset, 4 blank checkpoints and 519 finite parameter instances. The arbitrary-size argument is separate.

## 1. Words, calls and inherited arithmetic

Let P mean `1100`, let Z0 mean an all-zero exterior, and let juxtaposition denote concatenation. Write raw(W) for E scanning the zero immediately before W, with every cell to its left zero. Unspecified trailing tape is zero. Write F(L;R) with **scanned-left** L (nearest first, starting at the scanned cell) and right-after-head R (nearest first). The halt state is Z, not Z0.

We reuse the positive-list arithmetic of the MIT [P6_G64 construction, Teruhashisama / Gemini-neon](https://github.com/Teruhashisama/bb9-gt-g64-lean/tree/a32b0465719aa6b3d1610cf245425b0ecc90d2a8/lean4/BB9). Write K(ds,a,b;T) for raw(`1^(2b+1) 00 1^(2a) 00 enc(ds) T`), with enc(d)=`1^(2d)00`. Its main register b first gains 3a. Each positive unit at depth j applies U_j, and a cleared digit's `00` advances depth. For x≥j, U_j(x)≥x+1, U_j flips parity, and its [arrow bound](https://github.com/Teruhashisama/bb9-gt-g64-lean/blob/a32b0465719aa6b3d1610cf245425b0ecc90d2a8/lean4/BB9/Bound.lean) is U_j(x)≥3 ↑^j (x+3−j) for j≥1. U_0(x)=3x+9. These are inherited facts, not new bounds on the U_j themselves.

Here is the transfer of the positive kernel to the actual table. The preserving sweeps are A on rightward 1s, and E and F on leftward 1s. Each of these little films reads only its displayed window (head positions are zero-based):
 
| Input state, head and word | Output state, head and word | Ticks |
|---|---|---:|
| E,1,`001` | A,3,`111` | 6 |
| A,1,`1000` | F,−1,`1100` | 6 |
| A,1,`1001` | E,−1,`1100` | 6 |
| F,0,`0111` | A,4,`1001` | 4 |
| F,3,`101010` | F,−1,`101100` | 10 |
| F,2,`00010` | E,1,`00100` | 7 |

Together with the sweeps these give MC(p), START(p), FW(n) for n≥1, TURN(n) for n≥1, BW and FINB with the same endpoints as the [positive-list proof](https://github.com/Teruhashisama/bb9-gt-g64-lean/blob/a32b0465719aa6b3d1610cf245425b0ecc90d2a8/lean4/BB9/CoreRules.lean). More explicitly:

* MC takes raw(`1^p 001 T`) to raw(`1^(p+3)00 T`), moves the head two cells left, and takes 2p+12 steps. START takes raw(`1^p 000 T`) to F(`0 Z0`;`1^(p+3)00 T`) at displacement −2 in the same time. Both concatenate the E film, the remaining rightward A sweep, the appropriate A film, and the remaining left sweep. We only use p≥1.
* FW sends F(`0 L`;`1^(n+2)000 T`) to F(`001 L`;`1^(n+1)00 T`), at displacement +2 and cost 2n+8. It takes the F/`0111` film, the remaining A sweep, the A/`1000` film and the F sweep. TURN uses two A sweeps and two A/`1001` films, coupled by `E0,F0,B0`: F(`001 L`;`1^(n+2)0011 T`) reaches F(L;`10 1^(n+5)00 T`) at displacement −3 in 4n+25 ticks. The split one-marker turn TURN4 uses the same first sweep, then A/`1000` for its second sweep when T begins with zero: F(`00 L`;`1^(n+2)001 T`) reaches F(`0 L`;`1^(n+5)0 T`) at −1 in 4n+23 ticks. In each turn the first E sweep crosses n+1 ones and the second returning sweep crosses n+5 ones in total, including the ones already crossed in the tiny films.
* The two last rows are respectively one BW consuming two `01`s of the scanned-left side and inserting P after the right prefix `10`, and FINB at the blank-left boundary. The illustrated films do not touch the remaining right suffix. In the BW row the final F scan moves one cell outside the film without reading it.

In particular the raw version of R23 is valid for **either parity** of the first run p when p≥2d+1: START, 2d+1 positive FWs, TURN(p−2d), d BWs and FINB give
```
raw(1^p 0^(2d+4) 11 T) -> raw(100 P^d 1^(p+5−2d) 00 T).
```
This moves the head −4 and takes (4d+8)p−4d²+20d+54 steps. Substituting p=2b+1 gives the ordinary R23. Iterating MC gives MCS and R1ITER, so the usual positive clearing induction transfers with arbitrary suffix. No unrestricted zero-argument FW or ordinary upstream exhaustion rule is assumed here.

## 2. Native marker moves

The new zero-argument exit is the seven-step F film `0011000` at index 1 -> `0100100` at index 0, with state F. It removes the right pair of ones, moves F one left and leaves right `1001`. We will call it END. The new 11-step scar film is F `1011010` at index 4 -> F `1011100` at index −1. It turns the isolated left scar with its two neighboring pairs into the real right prefix `10 11100`, without reading the remainder. The eight-step F film `0110` at index 1 -> `1001` at index −1 implements
```
F(1(01)^r L; 10 X) -> F(1(01)^(r−1) L; 10 01 X)    [r≥1].
```
At r=0, if L begins with two zero cells, the same film lands on a blank with right `10 01 X`. FINB then returns to raw notation. Head shifts below are relative to the entering E.

**Odd-mark reset.** If B>k≥0, then
```
raw(1^(2B+1) 0^(2k+5) 1) -> raw(100 P^k 11100 P^(B−k+1) 01).
```
START and 2k+2 positive FWs leave left `0(01)^(2k+2)` and right `1^(2(B−k)+2)001 Z0`. TURN4 leaves left `01(01)^(2k+1)` and a right run of length 2(B−k)+5. Use 2(B−k)+3 positive FWs and END. The unprinted left rim is `(01)^(2(B−k)+3)1(01)^(2k+1)`; the right is `10 01`. Use B−k+1 BWs, the 11-step scar, then k BWs and FINB. The output is at E−4 after 4B²+60B+130−20k ticks.

**Two framed returns.** For b>j≥0, g=2 or 4, and arbitrary T:
```
raw(1^(2b+1) 0^(2j+4) 1 0^g 11 T)
   -> raw(100 (01)^(2j+1) P^((g−2)/2) 1^(2b+10−2j−g) 00 T).
```
START, 2j+1 positive FWs and TURN4 leave F on left `01(01)^(2j)` and right `1^(2b+6−2j) 0^(g+1)11 T`. Use g−1 positive FWs and TURN. The remaining scanned-left is `(01)^(g−2)1(01)^(2j)`. The (g−2)/2 BWs and 2j+1 eight-step F films followed by FINB give the stated result at E−5. Unlike an ordinary laneTwo/LaneFour, this proof does **not** borrow a terminal state-C wall. The checker gives both exact clocks.

**Fusing alternation.** For r,w≥1, raw(`100 (01)^r 1^w T`) becomes raw(`1^(1+3r+3w)00 T`). START leaves a length-four run. The first r−1 TURN4 calls consume one alternating mark and add three to the run each time. On the last call the second A sweep ends using `001`, not `000`; it gives E on the left, a length-(4+3r) run and remaining `00 1^(w−1) T`. Apply w−1 MCs. In particular fusing a single run surrounded by P's trailing zeros adds two zeros to the original gap, rather than one.

**Last double mark.** For b>j≥0,
```
raw(1^(2b+1) 0^(2j+4) 1 00000 1)
   -> raw(100 (01)^(2j+1) P 11100 P^(b+1−j) 01).
```
The first START/FWs/TURN4 leave left `01(01)^(2j)`, right `1^(2b+6−2j)0^6 1`. Four more FWs and another TURN4 leave left `01(01)^3 1(01)^(2j)`, right `1^(2b+5−2j)` then blanks. Use 2b+3−2j positive FWs, END, b+1−j BWs, the scar film and one more BW. The remaining left `1(01)^(2j)` is consumed by the eight-step films and FINB. The total is 4b²+80b+217−34j, head−5. For j=0 and 1 the checker next verifies the entire fixed prefix `100 (01)^(2j+1) P 11100 P` decodes to `1^(54j+163)0^6`, with arbitrary right remainder, in 11,149 or 19,275 real steps. This consumes one P, leaves all further symbols at their original absolute positions, and never enters Z. Only j=1 is needed on the blank orbit below.

## 3. The actual queue and infinite orbit

Define Q_d(p,m)=raw(`1^p 0^(2d+4) P^m 01`), for even p, d=1 or 2, and p≥2d+2. When m≥2, the raw R23 consumes the first P, interpolating `100 P^d 1^(p+5−2d)0000 P^(m−1)01`. Clear the a=1 and the d−1 ordinary one-digits; at depth j=d−1 there are p/2+2−d further units from the odd run. They leave an outgoing register c and the literal suffix `1 0000 P^(m−1)01`. The g=4 framed return consumes a second P. Fusing its first P with its alternating prefix produces the fixed lead p0=6j+10 before a four-zero gap and the even run 2c+6−2j. Native R23 at d=0 followed by MCS consumes two ones of this run at a time, updating p0 -> 3p0+16. Once the run is gone its two adjacent four-zero gaps join. This proves
```
Q_d(p,m) -> Q_2((6d+12) · 3^(c+4−d) − 8, m−2).
```
There is no testing of a gigantic numeral by the checker. This polynomial/exponential identity follows by iterating the elementary native update. The resulting even scalar is ≥p+8 (use c≥p/2+3 and 3^n≥n+1), so all future preconditions hold. At m=1 the same first R23 and positive calls leave the tail `1 00000 1`; the last-double-mark proof gives exactly raw(`1^(54j+163) 0^6 P^(c−j) 01`).

**Cold orbit.** A/blank reaches raw(`1^7 0^5 1`) at step 106, the first pop-dense marked word at 452, raw(`1^10 0^4 P^4 01`) at 512, and Q_1(46,3) at 1486. Apply the Q update once, then the j=1 terminal. This gives an ordinary K with b=108, a=0, list `[0] ++ [1]^(c−1)`, tag `01` and length k=c. The first Q positive stage starts at 3 and has 24 U_0 units; the next starts at 18 and has p/2 U_1 units with p=(18·3^(((15·3^24−9)/2)+3)−8). In particular this first k exceeds six.

**Full diagonal.** From this K, B is the ordinary cleared register, so B≡k−1 (mod 2): the seed is even and k−1 units flip it. Apply the odd-mark reset of §2. The prefix P^k provides a=1 and k−1 one-digits. At depth j=k−1 consume the first pair from `11100`, leaving register C and `1 00 P^(B−k+1)01`. (C is a number here, not a state.) The g=2 return and alternating fusion give Q_1(6C+28,B−k). Its queue length m=B−k is odd and huge. Reduce by twos to Q_2 at m=1 and apply the j=1 terminal: the result is the exact same K shape with new k equal to the terminal c, not just a word of unspecified interpretation. It has k'≥2m+1, since each of the (m−1)/2 updates grows p by at least eight and the last positive stage starts from 18 with p/2 units.

For k≥6 the arrow bound gives B≥3 ↑^(k−1) (110)>2k. Hence k'−1≥2(B−k)>B≥3 ↑^(k−1)3. With g₁=3 ↑↑↑↑ 3 and g_(i+1)=3 ↑^(g_i)3, the true first rank k₀>6 yields k₁−1>g₁ and inductively k_i−1>g_i. The genuine tape at k₆₄ contains at least 2(k₆₄−1) ones, so that finite checkpoint also takes more than g₆₄ native steps from blank. But the invariant continues forever; it never executes C1. The table is therefore neither a halter with that score nor a leaderboard claim. The outstanding problem is a reachable delayed stop preserving the whole same-table orbit before it fires.
