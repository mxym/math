# A single cleared scalar becomes a dense diagonal rank

**BB(8) construction research by mxym. This is not a blank-tape Graham bound.** A native eight-state binary scheme takes a single unary scalar on otherwise blank tape, constructs that many positive digits, clears them and halts. In particular *a previous genuine warm diagonal with empty suffix feeds this transformation automatically*: no second externally supplied large operand and no second marker are needed between those two evaluations. The standard A/blank orbit of the printed table halts at tick **451** with **13 ones**, not at a Graham-scale time.

```text
1RC1RA_1RA0RG_0RD1RH_0LE0LD_0LF1LE_1RB1LF_0LD0RA_0LD1RZ
```

This is a different controller from the [double-gap companion](../bb8-framed-unary-rank-splice/double-gap/README.md). It moves the halt test to the neighbor of an executing C1. C1,H0 on a following 0 imitate the previous C1,G0 double-gap erasure; C1,H1 on a following 1 preserve both ones and enter Z. All 13 original A–G rows other than C1 are retained, including the unguarded G1. This matters: the last FW in the construction below has parameter zero and is **not** available in the earlier G1-guarded table.

## Native one-register reset, with a finite frame

Notation: E scans the displayed zero, both exterior tapes are ordinary binary tapes. Fix b≥0, D≥2b+6, and let T be *any* suffix. In exactly **4b²+38b+62** steps,

```text
0∞ [E>0] 1^(2b+1) 0^D T
  -> 0∞ [E>0] 1 00 (1100)^(b+1) 1 0^(D−2b−3) T .
```

The new head is exactly four cells left of the old one, and the absolute coordinates of T do not change; it is never read. In particular if the right exterior beyond the register is all zeros, the new configuration is **K([1]^b,1,0)** with the ordinary final singleton 1. With nonblank T the same positive clearing works, but the post-clearing terminal behavior must not be borrowed from the all-zero-exterior case.

Here is the proof, using the seven-state kernel of [Teruhashisama / Gemini-neon](https://github.com/Teruhashisama/bb9-gt-g64-lean/blob/a32b0465719aa6b3d1610cf245425b0ecc90d2a8/lean4/BB9/CoreRules.lean) (MIT). Its elementary actions occur in the 13 retained rows, including those of the fixed [core transfer audit](../bb8-blank-mod81-odometer/README.md); its outer C1 action is **not** used. In a left-facing F configuration, the scanned bit starts the nearest-first **left** stream, not the right stream. All absolute head offsets below are relative to the original E.

1. START, with p=2b+1, takes 4b+12 ticks. F now scans a zero at −2; its left is blank and its right begins with w=2b+4 ones and D−1 zeros.
2. Put n=w−1. Use FWS(n,0), valid since D−1≥n+2. It leaves F with scanned-left `0 (01)^n` then blanks, and right `1 0^(D−w) T`. The constituent FW arguments are w−2 down to 0; FW(u) runs in 2u+8 ticks and moves the head two cells right. Total (w−1)(w+6).
3. The 7-tick framed END2 reads only the two bits `10` on F's right. More precisely scanned-left `001 L`, right `10 R` become scanned-left L, right `10100 R`. The actual actions are F0,B1,G0,D0,E1,E0,F1. This removes one left 01 and moves the head three cells left. There remain w−2=2(b+1) such pairs on the left. The next literal BWS(b+1) eats these, moving four cells left and writing a right-hand `1100` token per eight ticks. Its left is now blank; immediately to the right is `10 (1100)^(b+1) 1` and a run of zeros before T.
4. The 5-tick FINB at the blank boundary produces the initial E register `1 00` before the tokens. Accounting for head shifts (−2,+2(w−1),−3,−4(b+1),−1) gives −4. Equivalently the exact absolute offset is verified by matching START/FWS/END2/BWS and the FINB window. The last singleton is at coordinate 4b+4; T begins at coordinate 2b+D+2, leaving D−2b−3 zeros between. The total of the four costs is the stated polynomial.

## Entire second evaluation and literal stop

With all-zero right exterior after the starting scalar, use the first `1100` token as a=1; the other b tokens are digits all equal to one. R1ITER gives initial clearing register 3. Clear all b digits with the ordinary arbitrary-tail CDP. If b≥2, the last depth is j=b−1 and the register x at that point is at least 3+(b−1). Thus the [upstream U_lower](https://github.com/Teruhashisama/bb9-gt-g64-lean/blob/a32b0465719aa6b3d1610cf245425b0ecc90d2a8/lean4/BB9/Bound.lean) gives the final scalar B′≥3 ↑^(b−1) (x+3−j)≥**3 ↑^(b−1) 6**. The ordinary singleton guarantees that R4x(b,B′) applies. Its wall has C on the first of two ones; nearest-first left is `1001 (1010)^b`, right `(1100)^(N+1) 1` with N=B′+1−b≥1. The two real transitions C1,H1 enter Z and preserve the two scanned ones. Final population is **(2+2b)+(2N+3)=2B′+7**.

In the special native E/blank orbit, E reaches a bare 5-one scalar at tick 55 and K([1,1],1,0) at tick 209; this is a small instance, not a huge free scalar. Starting the printed machine in A instead gives the 451-tick run mentioned above.

## Connecting a preceding actual diagonal

For b≥j≥1 initialize the assigned double-gap C word `0∞ 1^(2b+4) 00 1^(2j−2) [C>1] 00 11 0∞`. The first two moves are C1,H0. They agree, at their actual tape endpoint, with the C1,G0 of the [double-gap splice](../bb8-framed-unary-rank-splice/double-gap/README.md). Its direct eraser and the 13-row CDP then give **a bare scalar V=Uⱼ(b)**: the arbitrary tail was chosen to be all zeros, so there is *no final singleton*. This is the actual input of the just-proved reset with b replaced by V. It constructs K([1]^V,1,0), performs the whole second evaluation with B′≥3 ↑^(V−1) 6, and genuinely halts with 2B′+7 ones. In the (1,1) instance the first computation literally supplies V=198, hence the second real list has 198 digits. This is two joined adaptive computations from a **nonblank** start. It does not yield 64 such stages on standard blank. In particular the second pass creates an ordinary final singleton unconditionally; treating it as another absent sentinel would be a false third evaluation.

Run `python3 verify.py`. It checks the exact head and all finite tape cells over a grid of finite frames at the sharp sufficient bound and above, audits the critical END2 window with arbitrary external bits, and replays the full (1,1) path through both the scalar and the 198-digit input. The final evaluation at that depth is not simulated; its termination and bound are given by the kernel induction above. No Release or leaderboard submission.
