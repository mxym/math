# A blank-tape two-marker halter with a native descending rank frame

**Research by mxym, December 2026.** One eight-state binary table builds its own markers on blank, completes a diagonal of enormous but finite rank, and eventually executes a real write-and-halt. This is a **one-diagonal halter**, not a claimed new record or a proof of BB(8) > Graham's number. The contribution is a same-table interface that converts old rank to ordinary input digits and also creates a fresh right marker, plus an explicit terminal branch.

```text
0RG1RZ_1LC0RD_1RA1RC_1LA0RH_0LF1LE_1RB1LF_0LE0LG_1LD1RC
```

[Machine](machine.txt) · [Native verifier](verify.py). Run `python3 verify.py`. It checks 15 fixed films, the actual standard cold checkpoint and 454 finite instances of the parameterized rules. The huge run is proved by composing those rules; it is not simulated.

## Conventions and positive evaluator

For simpler comparison with [the previous odd-marker generator](https://github.com/mxym/math/tree/9aa814189446990887247996a2b92c2e7857e6ba/research/euclidean-tensor-geometry/busy-beaver/bb8-odd-marker-two-token-loop), swap A and C for the **logical** labels in the proof. The table then reads
```text
1RC1RA_1LA0RD_0RG1RZ_1LC0RH_0LF1LE_1RB1LF_0LE0LG_1LD1RA
```
Printed A/blank is logical C/blank. Let P=`1100` and S=`1001`. Write raw(W) for E immediately before W, scanning 0, with a blank left exterior. In F(L;R), L is scanned-left (nearest first including the current cell), and R is right-after-head. All exteriors are blank unless specified.

We reuse the [MIT positive evaluator of Teruhashisama and Gemini-neon](https://github.com/Teruhashisama/bb9-gt-g64-lean/tree/a32b0465719aa6b3d1610cf245425b0ecc90d2a8/lean4/BB9). In raw form K(ds,a,b;T) has right `1^(2b+1) 00 1^(2a) 00 enc(ds) T`, with enc(d)=`1^(2d)00`. Clear a into b+3a, then each positive unit at depth j applies U_j, and the two zeros after a cleared digit advance depth. A pair may also be cleared at depth j in a longer right run, leaving its arbitrary suffix unchanged. For x≥j, U_j(x)≥x+1 and U_j flips parity; U_0(x)=3x+9. For j≥1, the [upstream arrow bound](https://github.com/Teruhashisama/bb9-gt-g64-lean/blob/a32b0465719aa6b3d1610cf245425b0ecc90d2a8/lean4/BB9/Bound.lean) is U_j(x)≥3 ↑^j (x+3−j).

Only logical H0 changes relative to the pinned odd-marker generator. Its six positive films and three unary sweeps all avoid H0 and C1. Therefore its MC, START, positive FW, TURN, TURN4, BW and FINB endpoints transfer under their stated preconditions. In particular, for p≥2d+1, either parity of p, and arbitrary T, the framed native **raw R23** is
```
raw(1^p 0^(2d+4) 11 T) -> raw(100 P^d 1^(p+5−2d) 00 T).
```
Its composition is START(p), 2d+1 positive FWs, TURN(p−2d), d BWs, then FINB. MC consumes the first 1 of `1^p 001 T` after the two zeros, increasing p by 3 and leaving `00 T`. Do not reuse the old END or its controllers; their zero-argument paths do read H0.

## 1. The rank-preserving framed return

These four small films, in ordinary left-to-right word order with zero-based head indices, are the new terminal part of a framed return:

| Input | Output | Native ticks |
|---|---|---:|
| F,4,`1010110` | F,0,`1011001` | 12 |
| F,4,`101010` | F,0,`101100` | 10 |
| F,2,`0010` | E,0,`0100` | 8 |
| F,2,`00110` | E,0,`01001` | 10 |

For F(`1(01)^(2j)`; `10 X`), the first film consumes two left pairs and makes the new right prefix `0 P 1` before X. Repeat the second film to add each further P, then use the third at the blank left boundary. At j=0 use the fourth directly. Thus in 10(j+1) steps it returns to raw(`100 P^j 1 X`), without reading X. In particular the extra `1` is written **before** X, not after its first data block.

For b>j, g=2 or 4 and arbitrary T, take the native entrance below:
```
raw(1^(2b+1) 0^(2j+4) 1 0^g 11 T)
 -> raw(100 P^j 1 P^((g−2)/2) 1^(2b+10−2j−g) 00 T).
```
The positive prelude is START, 2j+1 positive FWs and TURN4 on the first marker, then g−1 FWs and TURN on the next pair. At this point F has scanned-left `(01)^(g−2) 1(01)^(2j)`, right `10 1^(2b+10−2j−g)00 T`. Use (g−2)/2 BWs, then the new four films as above. This proves the displayed equation, at displacement −4. It also shows precisely why a four-zero frame creates the **odd scar** `11100` before the long run, whereas a two-zero frame makes that run itself odd.

## 2. Double- and triple-marker ports

The new zero-FW exit sends F,3,`010011000` to F,0,`010100100` in eleven steps. In the notation above it consumes one remaining left pair of a positive-length `(01)` strip and leaves the right prefix `10 S`. The 12-step double-scar film sends F,5,`10111010` to F,−1,`10111100`, adding `111100` after the right `10` prefix. Finally F,2,`01010` -> E,0,`01100` takes eight ticks and handles a lone left pair. These read only their printed windows.

For a double-marker entrance raw(`1^p 0^(2j+4) S`) with p≥2j+2, use START and 2j+1 positive FWs, TURN4 on the first marker, one more FW, and TURN4 on the second marker. F now has scanned-left `011(01)^(2j)`, right `1^(p+7−2j)` then blanks. Use p+5−2j positive FWs and the new zero-FW film. The unprinted left consists of p+4−2j pairs, then `11(01)^(2j)`; the right is `10 S`.

* **p even.** Use p/2+2−j BWs. F now scans the rightmost of the two adjacent ones of the left scar; its right starts `10 P^(p/2+2−j)S`. On `011101` with F at index 2 the remaining actions are `F1,F1,F0,B1,D1,H1,A0,C1`. The tape becomes `100111` in that window and the machine enters Z. Total clock p²+38p+199−50j; final population **p+9**. The last film has net zero population change. This is the native halt, not an extrapolation of a sampled terminal branch.
* **p=2b+1 odd, j≥1.** Use b+2−j BWs, leaving one pair before the double scar. Use the twelve-step double-scar film, j−1 BWs, and the lone-pair finish. The output is raw(`11 00 P^(j−1) 111100 P^(b+2−j) S`), at −3 in p²+38p+196−40j ticks.

The triple-marker port needed at cold start has j=0. Its input is raw(`1^(2b+1) 0000 1 0000 S`). Between the first and second TURN4 use three FWs rather than one; between the second and third TURN4 use one FW. The same right cleanup, new END and b+2 BWs leave scanned-left `(01)11(01)^2 1`, right `10 P^(b+2)S`. The double-scar film leaves `(01)1` followed by blanks. F,3,`011010` -> E,0,`011100` in nine ticks finishes that boundary. Thus the result is raw(`111 00 111100 P^(b+2) S`), at −3 in 4b²+100b+315 ticks. Four MCs yield raw(`1^15 0000 P^(b+2) S`), exactly K([1]^(b+2),0,7;S).

## 3. Finite queues in the actual standard halter

Let Q_d(p,m;X)=raw(`1^p 0^(2d+4) P^m X`), with p even. For d=1 or 2 and m≥2, raw R23 consumes the first P. Clearing a=1 and d−1 digit units, then the odd run of length p+5−2d, leaves a marker `1 0000 P^(m−1)X` at depth d−1. Define
```
c1(p) = U_0^((p+2)/2)(3);      f1(p) = 18 * 3^(c1(p)+3) − 8
c2(p) = U_1^(p/2)(18);         f2(p) = 144 * 3^(c2(p)+1) − 8
```
Here a function superscript means iteration. These are genuine queue updates Q_d(p,m;X) -> Q_2(f_d(p),m−2;X), for these reasons:

* For d=1 the four-zero return gives `100 11100 1^(2c1+6)0000 P^(m−2)X`. MC on the first run of three sets p0=10 with gap 4. On the following even run, raw R23 with depth zero and MC of its new auxiliary run consume two ones, giving p0 -> 3p0+16. After c1+3 repeats the two adjacent four-zero gaps join. This is f1.
* For d=2 the four-zero return gives `100 P 11100 1^(2c2+4)0000 P^(m−2)X`. Clear a=1 and one pair at depth zero. Register 18 now faces the remaining marker with two zeros before the even run. The two-zero return consumes its first pair, giving `100 1^45 00 1^(2c2+2)0000 P^(m−2)X`. Merging the length-45 run sets the even register p0=136, with four zeros before the remaining run. Its c2+1 two-one updates and the final merged gaps give f2. More generally the framed two-zero return with j≥1 reduces depth by one and consumes one pair of a protected following run, so the same local rules carry a real descending depth when it is present.

In both updates f_d(p)≥p+8, directly from c_d(p)≥p/2+3 and 3^n≥n+1. All live R23 and positive calls satisfy the depth preconditions. The arbitrary suffix X is preserved and not read by these complete updates.

**Literal cold and one enormous diagonal.** At native step 1330 printed A/blank reaches Q_1(46,1;S). Raw R23 and the positive evaluator leave the triple-marker port at depth zero with c=U_0^24(3)=(15·3^24−9)/2. The triple reset of §2 builds a **true list of length k=c+2**, seed 7, all digits one and suffix S. In particular k is odd and exceeds six. Clear this whole list, giving B≥3 ↑^(k−1)10 and B≡k+1 (mod 2), from the seed and the unit toggle. The positive evaluator leaves raw(`1^(2B+1)0^(2k+4)S`).

**Full path from there to Z.** The odd double reset gives `11 00 P^(k−1) 111100 P^N S`, where N=B+2−k. MC on the first P sets p=8 at gap 4. Raw R23 at depth zero and then MC on the new auxiliary run consume the second P, setting p=40 at gap 6. The remaining prefix P^(k−3) is even in length. Apply the two-token updates to that prefix, treating everything from `111100` onward as an untouched suffix. This gives an even register p at gap 8 followed by the wide token `111100` and P^N S.

Apply raw R23 there, taking the first pair of the wide token. Its odd scalar gives c2(p) at depth one with a marker, two zeros and the second pair of the wide token. The two-zero return gives `100 P 1^(2c2(p)+7)0000 P^N S`, and its positive calls leave c*=U_0^(c2(p)+3)(3) at depth zero with marker then four zeros before P^N S. The four-zero return at depth zero followed by the same length-10 even merge as above consumes one body P, giving Q_2(18·3^(c*+3)−8,N−1;S). Now N−1=B+1−k is **even**. The f2 updates run to zero tokens. The actual remaining word is exactly the even double-marker terminal of §2 at j=2, so its last instruction writes 1 and enters Z.

This also defines the exact final population: if p_f is the argument of that last even double-marker terminal, then Σ=p_f+9. Since the final body has (B+1−k)/2 updates each increasing p by at least eight, p_f+9>B and S(M)≥Σ>3 ↑^(k−1)10. This is a lower bound for this table, not a comparative record claim. It does not establish a second full diagonal on this cold orbit. The next target is a controller that can continue to larger variable rank for a provably sufficient number of rounds rather than stop on this first even queue.
