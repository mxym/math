# Five seeded marks and nonhalting tower growth; a separate finite two-wall comparator

This package gives two eight-state, two-symbol machines. **W**, from five specified nonzero tape cells, repeatedly uses the length of its previous output to determine the number of doubling rounds in its next computation. Its phase parameter grows by iterated exponentiation. **W has no halt instruction.** The different machine **F** truly halts on the stated family of prepared tapes, with exactly `(a+5)·2^n+4` ones. Neither theorem improves a Busy Beaver bound. In particular, the five marks are not generated from a standard blank input.

The distinction from the [single-transfer regression](../eight-state-blank-regression-and-transfer/README.md) is *feedback*: W does not stop after representing a number as pairs. It erases its long pair register, measures the resulting space by actual later computations, and returns to the same type of checkpoint with a larger register. Score is not conserved during that erasure.

**Reproduce:** `python3 verify.py` (standard library). The verifier runs F end to end, checks W's parameterized phase against individual machine instructions and whole tapes, and runs the five-mark seed literally through its first three wall checkpoints. The general proof does not infer an infinite orbit from those tests.

## Conventions and tables

The tape is bi-infinite. Unspecified cells are 0; the head starts at 0 in A except where a checkpoint explicitly specifies D. An instruction is write-bit / direction / next state. Z is a halt after the write and move. Rows are A,…,H and read-0 comes first.

```text
F  0RG1RB_1RA1RE_1LF0LD_1LC1RE_0RD0RH_0RG0LD_1RE1RA_1LC1RZ
W  0RD1RB_1RA1RE_1LF0LD_1LC1RE_0RD0RH_0RG0LD_0RH1RA_1LC0RG
```

An **ordinary bank** of size `a≥1` is `1^a [A] 11` with otherwise blank tape to the right. A *wall* means specifically marked cells to its left, not a tape endpoint. Translate the head to `h`. Write `S1` for the instruction of state S reading a one.

### The common doubling round

If the three cells immediately left of the bank are blank, both tables take exactly `2a²+13a+23` moves to reach a bank of size `2a+5` at `h+a+3`, with the same right word 11. Its left edge moves **two cells left**, regardless of `a`. Farther-left cells are unaffected.

Here is the tape bookkeeping. `A1 B1 E0 D0 C0 F1` puts D back at `h`, on the rightmost of `a+1` bank marks, with `(01)^1 1` to the right. In general, D on a bank mark followed by `(01)^d 10` uses
```text
D1 (E0 D1)^d E1 H0 C0 F1 (D0 C1)^d
```
to move one cell left, add one pair, and advance the final single one (the pulse) one cell right in `4d+5` moves. On exhaustion D is at `x=h−a−1` with `(01)^s1` to its right, `s=a+2`. The portion up to that point takes `2a²+11a+15` moves. If `x,x−1,x−2` are blank, `D0 C0 F0 G1` puts A at `x` on the word `1(01)^s1=(10)^s11`, with one new bank mark at `x−1`. Each `A1 B0` turns 10 into **11** here. Flattening the `s` pairs produces the claimed bank, location and clock.

## F: the terminating comparison

Start with exactly `11 0^(2n+2) 1^a [A] 11`, where `n≥0`. There are `n` unobstructed doubling rounds. At the next round the wall consists of marks at `x−3,x−2` relative to the exhaustion site above. Write `b=(a+5)·2^n−5` for the bank at the start of that last round, so `s=b+2`. F takes the following **31** transitions starting in D at `x`:
```text
D0 C0 F1 D1 E0 D1 E1 H0 C0 F1 D0 C1 D0 C0 F0 G1
A1 B0 A1 B0 A1 B1 E1 H0 C0 F1 D1 E0 D1 E1 H1
```
Only `[x−6,x+4]` is read in this suffix, and `s≥3`. The halt writes at `x+4`. The entire final support relative to `x` is the six cells `−5,…,0`, the even cells `2,4,…,2s`, and `2s+1`. The count is `b+9=(a+5)·2^n+4`. The last round takes `2b²+11b+46` transitions. For comparison, without the prepared wall F's genuine blank run reaches the ordinary bank of size 3 at head 2 in 12 moves and doubles forever.

## W: a self-financed tower from five marks

A wall checkpoint on W has D at a blank cell `x`. In coordinates relative to `x`, define its left support
```text
L(p,k) = {−2,−4,…,−2k} ∪ [−2k−p−1, −2k−2] .
```
The first set is empty for `k=0`. Assume `p≥2` even, `k≥0`, `s≥3`. The right word beginning at `x+1` is exactly `(01)^s1`. All other cells are blank.

**Phase theorem.** W reaches a new wall checkpoint of the same form, with the following exact update:

| Current wall | New origin | New `(p,k)` | New `s` |
|---|---|---|---|
| `p>2` | `x+2` | `(p−2,k+2)` | `2^(s+1)−3` |
| `p=2` | `x+4` | `(2k+6,1)` | `2^s−3` |

Start A at 0 with exactly `{−5,−4,−1,0,1}` marked. The initial bank has size 1. The common transfer reaches `(p,k,s)=(2,0,3)` at `x=−2` after 28 moves. Successive sizes begin **3, 5, 61, 2^62−3**. Since both formulas preserve the hypotheses, this is indefinitely iterated growth from that same finite seed, not a sequence of increasingly large input tapes.

### Proof of the phase theorem

Translate `x` to zero. `D0 C0 F1 (D0 C1)^k` leaves D on the rightmost of `p−1` bank marks at `−2k−3`, with word `(01)^(k+1) 1 (01)^s1` on its right. Apply the common one-unit transfer above: at `y=−2k−4` there are `p−2` bank marks left and right word `(01)^(k+2) 11 (01)^(s−1)1`. The new pulse is adjacent to the first mark of the old right register.

* If `p>2`, that bank is nonempty. The next `D1 (E0 D1)^(k+2) E1` reaches H at `u=2`. The residual marks left of `u` are `u+L(p−2,k+2)`: the last two block marks were consumed and the two new alternating positions survive. The whole prefix from the checkpoint took `18+8k` moves.
* If `p=2`, D at `y` already sees blank. The ordinary reset and flatten `D0 C0 F0 G1 (A1 B0)^(k+2)` put A at 0 on three consecutive ones. The ten instructions `A1 B1 E1 H0 C0 F1 D1 E0 D1 E1` reach H at `u=4`. The residual marks left of `u` are `u+L(2k+6,1)`: the surviving isolated mark is at 2 and the block runs from `−2k−5` through 0. The whole prefix took `30+8k` moves.

In both cases, from `u` rightward the exact support is `u,u+2,…,2s,2s+1`. W, unlike F, executes `(H1 G0)^(s−u/2) H1 G1`: it erases those even-position marks, preserves the last adjacent mark, and enters A at `2s+2`. The ten instructions `A0 D0 C0 F1 D0 C0 F0 G1 A1 B0` reset a size-three bank with right word 11 at that same head. No left wall is disturbed. Let `(p',k')` be the new pair in the table; its nearest mark lies at `u−2`. The free gap to the bank is exactly `2s−u`, so it permits `s−u/2−1` ordinary doubling rounds before a two-zero gap remains. Starting from bank 3 they leave a bank of size `8·2^(s−u/2−1)−5`. The common transfer, stopping before it processes the wall, adds two to that size to form the next right register. Its origin is `u`. This gives exactly the displayed formulas.

W's program has no transition to Z, so neither these very large checkpoints nor any other run of W is a halting-score witness. F's finite score and W's iterated growth must not be attributed to a single machine.
