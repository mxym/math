# The actual champ_232 exit: a blank-start block-painting halter

The eight-state machine below halts from a standard blank tape. It runs the published seven-state `champ_232` to its first positive C read, then replaces the final exit with a finite, linear pass over the actual output. If `b = W(20,5)` is the counter in the published proof, the modified machine writes exactly `4b − 28` terminal ones and takes exactly `8b − 142` steps after that first positive C read. The earlier H-extension proposal does not restart the evaluator on the blank run. **This is a scoped correction and a linear output transformation, not a second hierarchy evaluation or a BB(8) record claim.**

## Baseline, terminal tape, and credit

Jeff Ketchersid's [frozen champ_232 development](https://github.com/jeff87654/busy-beaver/tree/9d9a1a4fcaa5dbabc19e887e0fd834cb79567081/BB7) credits Argon with discovering the seven-state machine and includes its Coq proof. This note uses that original proof as a prerequisite; it does not claim to reprove or rerun that Coq development. The repository owner proposed routing the final C read through a new state H. The phase correction and eight-step block rewrite below are follow-up work.

For clarity, C1 and H0 denote the state/read pairs C reading 1 and H reading 0, not machine states. Let `T` be the number of completed transitions before public `champ_232` first reaches C1 on the blank tape. The [published run theorem](https://github.com/jeff87654/busy-beaver/blob/9d9a1a4fcaa5dbabc19e887e0fd834cb79567081/BB7/verify/C232_run.v) gives the exact configuration `cfin(20,b)` with `b = W(20,5)`. The [definition and exit lemma](https://github.com/jeff87654/busy-beaver/blob/9d9a1a4fcaa5dbabc19e887e0fd834cb79567081/BB7/verify/C232_rules3.v) for `cfin(k,b)` start the head at the first bit of this right word:

    (1100)^(m+1) 1 0^∞,    m = b+1−k,    k ≤ b.

There are exactly `2k+2` marks on the left, which read `1001 (1010)^k 0^∞` when read outward from the head, excluding the head cell. In particular, the right neighbor of the first C1 is 1. The public table uses an undefined C1 in Coq; its one-step version with C1 equal to `1RZ` halts at step `T+1` with `2b+7` marks. The recurrence for `W` is in the [published counter definitions and lemmas](https://github.com/jeff87654/busy-beaver/blob/9d9a1a4fcaa5dbabc19e887e0fd834cb79567081/BB7/verify/Clr.v).

## Why the original blank restart does not happen

The originally proposed H extension keeps all thirteen nonterminal slots and sets C1 to `0RH`, H0 to `1RD`, H1 to `1RZ`. Since H is unreachable before C1, its blank run agrees exactly with the proven original until tick `T`. C1 clears the scanned mark, moves right, reads H1 immediately, and halts. It never executes H0. It halts at `T+2`, with `2b+6` marks, not a new pass over the digit list.

A different, *prepared* word really can enter H0: start in C at head 0 with support `{-4,-1} ∪ {4i,4i+3 : 0≤i<N}`, so the first bit of `(1001)^N` lies **under** C. With the original H extension, `N=2,3` halt at 806 and 6,096 steps, with 18 and 60 marks, respectively. For `N≥4`, the finite prefix reaches C0 at −53 after 2,167 steps. It has read only between −54 and 12, so the tail from position 16 is intact. Four more steps reach the published digit-list interface `K(1;29,0,1^(N−4))` at E, head −55. The [published clearing theorem](https://github.com/jeff87654/busy-beaver/blob/9d9a1a4fcaa5dbabc19e887e0fd834cb79567081/BB7/verify/C232_clear.v) therefore applies directly to that entire list. The tail is additional input digits for the **same** clearing pass, not repeated H0 starts.

More precisely, after clearing the first digit, set `b₀ = U₀^29(3) = (15·3^29 − 9)/2`. The zero digit at depth 1 changes nothing. Iterate `b ← U_j(b)` for `j=2,…,N−3` in order to get `b_f`. The public inequality `U_j(x) ≥ x+1` gives the clearing precondition `j≤b` at each depth, and `N−2≤b_f` at exhaustion. The actual next C1 is then `cfin(N−2,b_f)`, whose right neighbor is 1. It halts in two more steps, with exactly `2b_f+6` marks. This result has a prepared tape and is not a blank-run score claim.

## A real finite exit on the native phase

Keep the public nonterminal slots again. Set **C1 = `1RH`, H0 = `1RZ`, H1 = `0RC`**. The full table is:

    A  1RB 0RG
    B  1RC 1RB
    C  0RD 1RH
    D  0LE 0LD
    E  0LF 1LE
    F  1RA 1LF
    G  1LC 0RB
    H  1RZ 0RC

At a literal block `1100` starting under C, the full action is:

| Offset from block start | Read slot | Operation |
|--:|:--|:--|
| 0 | C1 | Preserve the first 1 and move right to H |
| 1 | H1 | Temporarily clear the second 1 and go right to C |
| 2 | C0 | Go right to D |
| 3 | D0 | Go left to E |
| 2 | E0 | Go left to F |
| 1 | F0 | Restore the second 1 and go right to A |
| 2 | A0 | Fill the first 0 and go right to B |
| 3 | B0 | Fill the second 0 and go right to C |

The eight-step path touches no cells outside the block. It changes this block to `1111` and reaches C on the first cell of the next block. Repeat by induction for all `m+1` blocks. At the final isolated 1, C1 moves right to H0 on virgin zero, and H0 writes a final 1 and halts. The head then lies at relative coordinate `4m+6`. The earlier left tape is unchanged, and the painted right interval contains exactly `4m+6` ones.

Thus after the first C1, the exact additional clock is `8(m+1)+2`, and the exact score is `(2k+2)+(4m+6)=4b+12−2k`. With `k=20`, these are `8b−142` and `4b−28`, respectively. The total runtime is `T+8b−142`; this note does not give a separate exact numerical expression for the published prefix clock `T`. The original and modified scores are terminal scores, not counts of marks observed at some intermediate time.

## Replay

`python3 verify.py` runs without extra packages. It checks both native tables against the public finite start up to tick 3,959, confirms the two short prepared runs and the long prepared phase entry, and checks whole-tape equality and exact clocks for 540 instances of the eight-step fold. The induction above proves the fold for all valid `k,b`; the finite script does not attempt to run the enormous public prefix to its final C1.
