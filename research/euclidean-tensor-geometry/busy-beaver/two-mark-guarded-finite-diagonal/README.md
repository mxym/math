# Two prewritten ones give a finite diagonal run; the same blank-start table halts with two ones

**Standard start: state A, all zeros. This eight-state binary machine halts after 44 transitions with exactly two ones.** A *different input to the identical table*, state C at the origin with just the two marks **−10 and +15**, takes four self-financed rank jumps and then really halts with more than `f_ω³(13)` ones. This is not a new blank-start score or running-time bound for BB(8). The two starts must not be interchanged. The contribution is an external clock carried by one fixed mark, coupled to an output-to-rank mechanism; no huge initial distance or encoded list of calls is needed.

```text
1RG1RB_0LE0RD_1LB0RH_0RC0RB_0LF1RA_1LF1LA_1LC0RG_1RZ1RD
```

Rows are A through H; each row lists the read-0 and read-1 instructions. Each instruction writes, moves, then enters a state; Z is the unique halt. The tape is two-way infinite with blank 0. In `G(m,p;w)` the head is at the beginning of right word w, preceded by p zeros and then m consecutive ones, with everything else zero unless stated. Coordinates in the rules below are relative to the incoming head. State G is the evaluator, not the A of the standard start.

## 1. Both starts, literally

* From standard blank A, step 25 gives `G(1,2;1001)` at head +3. The pre-existing clock gap is only three cells. The terminal below takes 19 further moves, leaving Z at +8 and marks at **+4,+7**.
* From C with exactly −10,+15 marked, step 20 gives G at −2, with marks **−11,0,+15**. Thus there is a bank of one, width eight, two zero calls, a moving mark at 0 and a fixed guard at +15. Neither the initial bank nor a string of multiple stage commands was furnished as input.

Both are full-tape computations in the accompanying checker.

## 2. The two parity expansions

| Incoming | Result | Head shift | Literal moves |
|---|---|---:|---:|
| G(m,2;0t) | G(m+1,2;t) | +1 | 7 |
| G(m,p;0t), even p≥4 | G(1,p−2; 0^(m+1) 11 t) | −m−2 | (2p−1)m+2 |
| G(m,p;0t), odd p≥3 | G(1,p−2; 00 1^(m+1) t) | −m−2 | (2p+1)m |

All require m≥1. G1 clears a one and moves right in G; two ones therefore restore two width cells. The base trace is G0 C0 B0 E1 A0 G1 G1. For the other rows start with G0 C0 B0 E0, then set k=p−3. F writes k temporary ones scanning left and reads the next bank mark (F1). If another bank mark remains, A1 starts the alternating B1/D1 decoder on k+1 temporary ones. In even width it ends at a zero in B, and B0 E0 restarts F one cell left of its previous starting point. In odd width it ends in D: D0 sees the next cell through C, and C0 writes an additional return mark there before B0 E0 restarts F. The probed cell is the initially cleared B0 reservation on the first pass, and the preceding cleared frontier on later passes. Nonfinal passes cost 2p−1 or 2p+1 respectively. At the last mark `F0^k F1 A0 G1^(k+1)` costs 2p−3 and puts the singleton bank one cell left of the old bank. The generated word and clocks follow, including the two reserved ones.

In particular a complete zero call at p=2s+2 ends one cell right with the same width and new bank `G_s(m)`, where
```text
G₀(m)=m+1,        Gₛ₊₁(m)=Gₛ iterated m+1 times at 1.
```
This is rank induction on the even expansion. For s≥2, putting `A_j(x)=2↑^j x` and `A_0(x)=2x` gives `G_s(m)+3=A_(s−2)(m+3)`: the base s=2 is immediate, and higher iterations start at 4 after translation by three.

## 3. A continuing gate and a genuinely terminating gate

Let r≥1 and M be positive odd.

**Continue, M≥3.** From `G(M,2r;1000t)` the output is `G(1,P;001t)` at head +1, where `P=M−1`. There are also r−1 older marks, at `1−P−3k` for k=1,…,r−1. The exact time is `(4r+6)M+2r²+4r+5`. After the two zero calls, the moving mark is three cells right of where it began.

**Stop, M≥1.** On `G(M,2r;10010t)`, Z is reached at head +5 in `(4r+4)M+2r²+4r+5` moves. The entire final support is
```text
{2−M−3k : 0≤k<r}  ∪  {4}  ∪  {5+i : bit i of t is 1}.
```
In particular the terminal with blank trailing tail scores **r+1**, not M. The large intermediate bank has been spent on rank; it is the previously accumulated rank that now pays the final score.

**Proof of both gates.** The leading G1 raises the width to 2r+1. Apply the odd expansion r times, first on M and then r−1 times on one. The width-one singleton sees
```text
0 (011)^(r−1) 0 1^(M+1) u ,
```
where u starts at original position +2. G0 C0 B1 D1 B1 clears the remaining singleton and reservations, leaving D on the rest with a blank left side. For each short `011`, D0 C1 H1 reads the three cells, leaves just its **last** cell marked, and returns D. The first three cells of the long block behave identically. The remaining M−1 ones are erased alternating D1/B1, an even number, so D arrives at u. The r surviving marks are precisely `2−M−3k`, and the closest is M positions to the left of D.

If u starts `01` followed by zero, D0 and C1 erase the external guard and send H onto that zero. H0 is the actual 1RZ transition. If u instead starts `00`, D0 C0 writes a fresh mark at +3. B0 E0 starts the F scan two cells left of B's location, the width here being P=M−1. There are P−1 scanned zeros before the closest mark, followed by F1 A0 and P rightward G1 clears. The nearest mark shifts left by one and the older marks are untouched. This gives exactly the two calls, new mark and rank asserted above. To check the clocks, arrival at u costs `(4r+4)M+2r²+4r+2`: the odd expansions cost `(4r+3)M + Σ_{j=1}^{r−1}(4j+3)`; add one initial move, five at width one, 3(r−1) for the short receipts and M+2 for the long one. Then add three terminal moves, or 2P+5 for continuation.

## 4. Four jumps from the two specified marks

Old left marks do not spoil an even-width call. The parity proof works on the *maximal contiguous* bank. On its final A0 the new singleton can touch an older mark, in which case the new contiguous bank is longer. Rank induction and monotonicity give a finite full call, same outgoing head/width/suffix, with at least the clean value. Along the first pending child of each nonbase expansion the bank's left end advances at least one cell to the left, merging marks that it touches. At a continuing gate the farthest surviving older mark is at distance less than 3r from the new bank. If M≥6r+3, the `(P−2)/2=(M−3)/2` first-child descents of the first new call absorb them all. The second new call is therefore clean: its output M' is odd and at least `G_(r'−1)(1)`, with `r'=(M−1)/2`. At the ranks here this exceeds 6r'+3 (already true for r'=6 and increasing more than twofold per rank).

The two initial width-eight calls give `G₃(1)=13` and `G₃(13)=65533`. At the first moving mark, therefore, r₀=4 and M₀=65533, so r₁=32766. At incoming head positions **0,3,6,9** the following guards are absent and each stage continues. At **12**, +15 is exactly its guard and +16 is blank: the terminating gate fires with score r₄+1. The guard was never touched by an earlier call: each entire call restores the untouched right suffix and consumes just its leading zero.

For an explicit comparison, use `f₀(x)=x+1`, `f_(n+1)(x)=f_n^x(x)`, and `f_ω(x)=f_x(x)`. For x≥2, `f_n(x)+1≤A_(2n)(x+1)`: iteration of the inductive bound gives, with j=2n, `A_j^x(x+1)≤A_j^(2x−1)(2)=A_(j+1)(2x)≤A_(j+2)(x+1)`, using `A_j(y)≥2y` for y≥2. Also `A_(2x)(4)≥x+1`, so `f_ω(x)+1≤A_(2x+1)(4)=A_(2x+2)(3)`. For j≥1, `A_(j+1)(3)=A_j(4)≥2A_j(3)`. Therefore `s≥2x+7` implies `G_s(1)≥8(f_ω(x)+1)−3`. For sᵢ=rᵢ−1, i≥1, we have `Mᵢ≥G_(sᵢ)(1)` and `s_(i+1)=(Mᵢ−3)/2`. Beginning at s₁=32765≥2·13+7, this implies successively `s₂≥2f_ω(13)+7`, `s₃≥2f_ω²(13)+7`, and `s₄≥2f_ω³(13)+7`. Thus the **actual terminal score r₄+1** of the marked C-start is strictly above the upper bracket for [Ketchersid's M8 score](https://github.com/jeff87654/busy-beaver/blob/4af0b2b82cdccc9ab9ab108dbed68ce0eaad54ac/BB8/README.md), in the [same hierarchy convention](https://github.com/jeff87654/busy-beaver/blob/4af0b2b82cdccc9ab9ab108dbed68ce0eaad54ac/BB8/verify_m8/Defs.v). Only the comparison is borrowed. M8 starts blank; this high-scoring run does not.

## Replay

`python3 verify.py` uses only the standard library. It checks both literal starts, 384 base/even and 336 odd expansions, 270 continuing and 297 terminating complete gates with arbitrary test tails, and eight short end-to-end runs having zero through seven successful gates before halt. The enormous marked run is justified by the induction, not a timeout or an explicit simulation to its end.
