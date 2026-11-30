# Two marks at distance three encode arbitrarily high even ranks in m3

**mxym research note. This is a prepared-tape theorem, not a Busy Beaver record.** The machine starts in state C, not in standard state A on a blank tape. Its only nonzero inputs are two 1s three cells apart. Moving that pair four cells farther from the head roughly doubles the rank fed into the existing halting computation.

We use Kropitz's existing seven-state, two-symbol m3 unchanged:

```text
1RB0LC_1LC1RA_1RE0LD_0RB0LG_1RF0RC_1RA1RZ_0LC1RB
```

Set `U=01`, `V=11`, `I=1`, `K=011`, `D=U⁴`, `T=V²`. The notation `F(L|R)` puts state F on the first cell of R.

## Statement

For every integer `n≥1`, start with the head at 0 in C and the only 1s at `−4n−2` and `−4n+1`. After exactly

```text
24n² + 940n + 1776
```

ordinary transitions, the entire tape and head are represented by `F(V³ D^(n+3) T V K | )`. The subsequent unmodified computation reaches

```text
F(V U⁹ T^r V K | ),     r = 2^(n+6) − 8,
```

and really halts by the existing m3 rank theorem. The two initial units in `V U⁹=(V U) D²` are the same as in the published rank-56 seed. For `n=1,2,3` the ranks are 120, 248, 504. Our comparison is about the prepared score: these terminal one-counts strictly exceed the rank-56 score. We make no standard-blank lower-bound claim; a prewriter with extra states is not an eight-state construction.

For `n=1`, literal independent simulation gives `F(V⁵ U¹²⁰ V K | )` at step 38,244 (head +238) and the rank-120 program at step 133,043 (head +481).

## Input decoding and exact time

The first two instructions, C0 and E0, build `F(1001 0^(4n−2) V | )`. For every `m≥0` the following windows are exact:

1. `F(P 00 V | 0 U^m 00 R) → F(P V | 0 U^(m+2) R)` in `6m+12` steps, leaving both arbitrary flanks untouched.
2. `F(P 1001 V | 0 U^m 0000 R) → F(P I K U^(m+2) K | R)` in `8m+27` steps, again without reading either flank.
3. On a blank exterior, `F(I K U^(4n) K | ) → F(V³ U^(4n+12) V³ K | )` in `920n+1763` steps, with head displacement +21.

Apply the first window `2n−1` times with `m=0,2,…,4n−4`. They cost `24n²−12n` steps altogether. The second window with `m=4n−2` brings the cumulative time, including the first two instructions, to `24n²+20n+13`. The third completes the claimed clock.

## Why this rank, and why it halts

Use the [existing recursion proof](https://github.com/maxilism/busy-beaver-research/blob/af146c4250ac4c269e180c7edd681ea92a112525/support/verification/bb-8-2/rank56/lean/Recursion.lean) and [physical interpretation](https://github.com/maxilism/busy-beaver-research/blob/af146c4250ac4c269e180c7edd681ea92a112525/support/verification/bb-8-2/rank56/lean/Interpret.lean): the block `D^(n+3) T` evaluates to `T D^y`, where `y` is `n+3` iterations of `f₁(x)=2x+2` on zero, hence `y=2^(n+4)−2`. The left prefix is thus `V⁵ D^y`. The existing Peel on the last `4y` U's gives `F(V⁶ K | 0 U^(8y) 00)` after padding the blank right end.

We additionally certify the whole-left reset `F(V⁶ K | 0 U^m 00 R) → F(V U⁹ K | U^(m+1) R)` in `6m+221` steps. Shift removes the latter U's and stores `V^(8y+1)` before K. Since this is `T^(4y) V`, the claimed rank is `4y`.

In the [upstream score notation](https://github.com/maxilism/busy-beaver-research/blob/af146c4250ac4c269e180c7edd681ea92a112525/support/verification/bb-8-2/rank56/lean/RankSix.lean), set `j=r/2−1` and `p=2`. The program computes `x=iter(f_r,2,0)`, `z=iter(f_(4x),j+3,0)`, `w=f_(4z+1)(x)` and halts with `16w+8z+24` ones via the [terminal window](https://github.com/maxilism/busy-beaver-research/blob/af146c4250ac4c269e180c7edd681ea92a112525/support/verification/bb-8-2/rank56/lean/HaltWindow.lean). Rank, iteration count, and the successor functions are strictly increasing here, so these scores are strictly larger than the reference `r=56,p=2` score. The reference record is on **blank tape**; the present inputs are not.

## Checking the infinite family

Run `python3 verify.py`. It needs Python 3 and system `libisl.so.23`; there are no pip dependencies. Four affine trace certificates check the two moving-front windows, the long canonicalization, and the six-V reset. Literal simulations provide separate cross-checks. No software simulates the immense final run.

A trace phase is either a fixed instruction word, or a fixed word repeated `n−1` times. The checker maintains the exact integer set of positions holding a 1 as a function of n. Within a repeated phase, look for the nearest completed iteration whose footprint includes the queried cell; its last write controls the read, if that iteration exists. Otherwise the input tape to the phase controls it. A symmetric test chooses the last surviving write at every cell on exit. Integer-set emptiness checks enforce every read, all frame boundaries claimed above and equality with the entire final tape. The long phase description was inferred from small traces; it is the all-parameter certificate, **not the inference or the samples**, that proves the result.

**Attribution and scope.** This note uses the existing m3 machine and the word/rank machinery from [maxilism's pinned rank-56 development](https://github.com/maxilism/busy-beaver-research/tree/af146c4250ac4c269e180c7edd681ea92a112525/support/verification/bb-8-2/rank56) (CC BY 4.0). The two-mark distance formula, exact input decoder and its executable parametric certificate are the subject of this note. No priority assertion is required for the theorem.
