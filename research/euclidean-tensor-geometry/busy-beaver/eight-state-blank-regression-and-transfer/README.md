# Two eight-state machines: a blank-run regression and a conditional transfer

| Machine | What is proved | Standard all-zero start |
|---|---|---|
| R (regression) | A full trace with five intermediate tape checks | Halts after **2,531 transitions** with **39 ones** |
| T (transfer) | A block of `a` ones can be transferred into `a` additional readable pairs. An optional single marker causes a real halt without erasing the incoming bank. | **Never halts**, by the recurrence below |

These are different deterministic, two-symbol machines. This is a controller construction and a simulator regression, **not an improvement to either Busy Beaver lower-bound record**. The parameterized inputs to T are not blank inputs. Neither a previous machine table nor an external proof library is used by the checker. No priority claim is made.

Run `python3 verify.py` beside this file (standard library only). It checks R's complete physical tape at every listed checkpoint, cross-checks the blank run using two tape representations, and exercises both branches of T against exact step, head, state and whole-tape predictions. Finite examples test the implementation; the proof of T for arbitrary sizes is below.

## Machine specification and regression

The tape is infinite in both directions, head initially at cell 0 in state A. Each three-character instruction gives write bit, head direction, and next state; Z halts. Rows are A through H, and within each row the read-0 instruction precedes read-1. The final write and move count as one transition.

```text
R  0RG1RB_1RH1LC_1LB0LD_1LC1RE_0RF1RC_1LC1RE_1LF1RA_1RZ1RA
T  0RG0RB_1RA1RE_1LF0LD_1LC1RE_0RD0RH_0RG0LD_1RE1RA_1LC1RZ
```

Write `C_h(a,r;v)` for state A at cell `h`, with tape `1^a (01)^r [head] v` and zero elsewhere. A finite word may have trailing zeros. For R the following are **entire configurations** reached from the blank, not just counts of nearby marks.

| After transitions | Head | Bank `a` | Pairs `r` | Right word `v` |
|---:|---:|---:|---:|:---|
| 26 | 0 | 5 | 0 | 1111 |
| 151 | 7 | 5 | 5 | 11 |
| 462 | 16 | 5 | 11 | 11 |
| 1,137 | 29 | 5 | 19 | 11 |
| 2,528 | 50 | 5 | 31 | 1 |

The last three instructions read A1, B0, H0. The final one is written at 52, the halted head is at 53, and the ones are exactly `[-17,-13]` (all integers), the odd integers from −11 through 49, and 50, 51, 52. This gives 39. A finite deterministic trace verifies the assertion without extrapolation.

## The transfer on T

Let `a ≥ 1`, `r ≥ 0`, let `b` be either the two-bit word `00` or `11`, and let `t` be any finite tail. Adjacent expressions denote literal concatenation. Take `h=0`; translating all coordinates gives the identical theorem.

1. **Transfer.** Starting in `C_0(a,r; b 0^(a+1) t)`, T reaches `C_(a+1)(1,r+a+1; 11 t)` in exactly `2a²+(4r+9)a+5` transitions, without touching `t`. For `b=00`, the entire input to the right may be zero. The output `11` is supplied by the machine, not by a seed on that side.
2. **Conditional halt.** In place of the padding, put a marker at coordinate `ell`, where `4 ≤ ell ≤ a+2`: the initial right word is `b 0^(ell−2) 1 t`. T enters Z, writing at `ell` and moving to `ell+1`. Its final number of ones is exactly `a+r+2+|t|₁`, not a runtime proxy. Set `j=ell−4` and `d=r+2+j`. The time is `8+2r + j(4(r+2)+5) + 2j(j−1) + 2d+3`. This statement makes no classification of other marker positions.

### Proof against the transition table

Use `S1` or `S0` for the instruction of state S on that bit, not for a tape character. In a local configuration put D on the rightmost mark of a bank, followed by `(01)^d` and a moving mark (the pulse).

* **One successful transfer.** On a pulse followed by zero, the outward path `D1 (E0 D1)^d` preserves all `d` pairs and reaches E on the pulse. The steps `E1 H0 C0 F1` restore a new pair and advance the pulse by one. Then `(D0 C1)^d` shifts the intervening pairs one cell left. This costs `4d+5` steps, leaves D one cell farther left, and increases `d` by one. It does not read past the cell following the pulse. If that cell is instead a one, `E1 H1` clears just the pulse and truly halts on the obstacle; the outward scan has not erased the bank or its encoded pairs.
* **Entry with no supplied pulse.** Both versions of `b` reach E at 2 in two transitions, leaving 01 at 0,1. On the following two zeros, `E0 D0 C0 F1`, then `(D0 C1)^(r+1)`, put D at `−2r−2`. There are `a−1` remaining bank marks, `r+2` pairs and a freshly created pulse at 3. The entry takes `8+2r` steps. If `a=1` the remaining bank is empty and the completion branch starts immediately.
* **Completion.** After the remaining `a−1` successes, there are `s=r+a+1` pairs and a pulse to the right of D at the virgin cell `x=−2r−a−1`. The four steps `D0 C0 F0 G1` place A at `x` with a one-cell bank and right word `1(01)^s1t = (10)^s11t`. Each ordinary return `A1 B0` converts 10 into an additional 01 pair. The head is now at `x+2s=a+1`. Summing the entry time, the arithmetic progression of `a−1` successful transfers, and `4+2s` gives the stated transfer clock.
* **Stopped branch.** There are exactly `ell−4` successful transfers before the next outward sweep finds the obstacle. At that point D's bank has `a−1−j ≥ 1` marks, the rank has `r+2+j` marks, and there are the pulse, obstacle and tail. Only the pulse is lost. The last sweep and halt take `2d+3` steps, which gives both formulas.

Finally, a direct twelve-step blank run of T reaches `C_2(1,1;11)`. Applying the first branch on the unmarked right tape gives, for every `n ≥ 0`, bank 1, rank `1+2n`, head `2+2n`, right word 11 and time `12+4n²+16n`. This proves that T's standard blank run never halts, despite its genuine halting branch on other inputs.
