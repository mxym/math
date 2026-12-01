# The fifth exit of the physical eight-state controller

This companion to [mxym's eight-state four-clearing halter](https://github.com/mxym/math/tree/4af2498dc1ebac0478076208b726665a14e0c9ee/research/euclidean-tensor-geometry/busy-beaver/eight-state-four-clearing-halter/lean) covers the only residue not visited in that machine's original blank-tape proof. It does **not** change the machine, extend its actual blank run, or prove a Graham-number lower bound for a halting eight-state machine.

```text
0RD1RH_1RC0RG_1RA1RC_0LE0LD_0LF1LE_1RB1LF_0LD0RC_1RZ0LE
```

## Result

At the original physical tape interface `wall K N`, for all natural numbers `N ≥ K ≥ 40`, let `r = K mod 5`. [`BB8.fiveWay_native`](StageZero.lean) proves the following via native primitive machine transitions:

| r | Outcome of this branch | Parity of returned B |
|---|---|---|
| 0 | return with L = N + ⌊K/5⌋ − 3 | N mod 2 |
| 1 | return with L = N + ⌊K/5⌋ − 2 | (N+1) mod 2 |
| 2 | return with L = N + ⌊K/5⌋ − 1 | (N+1) mod 2 |
| 3 | reach the terminal state Z | not applicable |
| 4 | return with L = N + ⌊K/5⌋ − 3 | N mod 2 |

A return means that the machine really reaches `wall L (B+1-L)` for a value satisfying the original `GoodOut L B` predicate. In particular, `B ≥ 2L+100`. A returning branch can still halt in a later round. The new residue-zero theorem actually works for **K ≥ 20** with K ≤ N. It descends to controller port 5, retaining a stack of K/5−3 entries. The new port lemma handles an arbitrary protected tail: from `G 5 (4t+8) T`, t ≥ 1, it exposes two raw unary runs of lengths `2b+1` and `4t−2`, for some even b ≥ 5. The existing full clearing theorem then returns the claimed wall and parity. No bound on t, stack size, or tape length is imposed.

## Reproduce

Use the official Lean 4.36.0 distribution. With this repository checked out at the commit containing this directory, from its root:

```sh
ROOT=$(pwd)
WORK=$(mktemp -d)
BASE=4af2498dc1ebac0478076208b726665a14e0c9ee
DIR=research/euclidean-tensor-geometry/busy-beaver/eight-state-four-clearing-halter/lean
git archive "$BASE" "$DIR" | tar -x -C "$WORK"
cp "$ROOT/research/euclidean-tensor-geometry/busy-beaver/bb8-five-way-physical-controller/StageZero.lean" "$WORK/$DIR/"
(cd "$WORK/$DIR" && lake build && lake env lean StageZero.lean)
```

The base build has 40 jobs. The final check prints:

```text
'BB8.exit5_native' depends on axioms: [propext, Quot.sound]
'BB8.stage0_native' depends on axioms: [propext, Classical.choice, Quot.sound]
'BB8.fiveWay_native' depends on axioms: [propext, Classical.choice, Quot.sound]
```

No mathlib, external prover, `sorryAx`, custom axioms, simulated cutoff, or external Lake dependency. The residue 1, 2, 3, and 4 cases and the standard blank halting proof are from the [pinned base certificate](https://github.com/mxym/math/tree/4af2498dc1ebac0478076208b726665a14e0c9ee/research/euclidean-tensor-geometry/busy-beaver/eight-state-four-clearing-halter/lean); this extension proves residue 0 and combines the five cases.

## Attribution

Construction and research: **mxym**. The base adapts the MIT-licensed [seven-state computational core and Lean infrastructure by Teruhashisama](https://github.com/Teruhashisama/bb9-gt-g64-lean/tree/a32b0465719aa6b3d1610cf245425b0ecc90d2a8/lean4/BB9); see its [retained license](https://github.com/mxym/math/blob/4af2498dc1ebac0478076208b726665a14e0c9ee/research/euclidean-tensor-geometry/busy-beaver/eight-state-four-clearing-halter/lean/UPSTREAM-LICENSE). No nine-state blank or halting theorem is imported.
