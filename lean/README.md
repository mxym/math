# Eight-state four-clearing machine: Lean 4 halting certificate

The theorem is about this **specific** eight-state, binary machine, started in **A on the all-zero two-way tape**:

```text
0RD1RH_1RC0RG_1RA1RC_0LE0LD_0LF1LE_1RB1LF_0LD0RC_1RZ0LE
```

[The construction and mathematical score argument](../proof.md) are by **mxym**. In the standard encoding `H0=1RZ` writes 1, moves right, and enters the dedicated terminal state Z. Z is not a ninth active state and has no outgoing transition.

## Reproduce

Use the pinned official Lean 4.36.0 distribution. No mathlib, Python, simulator executable, remote oracle, or external Lake dependency is used.

```sh
lake build
lake env lean BB8.lean
```

The latter prints the kernel axiom dependencies of both end-to-end theorems. The finite window witnesses use kernel reduction and a general window-to-primitive-steps proof; the long runs are proved by induction on unbounded natural numbers, not executed or extrapolated.

## What is proved

- [`machine8_standard_string`](BB8/TM.lean) identifies the literal machine. `StdCfg` has an integer head and a tape `Int → Bool`; `stdBlank` is physical A at 0 with every cell false. All state references in the formal development are physical state names.
- [`blank_halts`](BB8/Halt.lean) proves that a finite number of standard primitive steps from `stdBlank` reaches Z, and that the resulting configuration is halted.
- [`blank_executes_H0`](BB8/Halt.lean) additionally exhibits the final predecessor in H reading zero, the last successful standard transition, the head displacement by +1, and the one written at the old head.
- The certificate connects the 211-step exact [blank start](BB8/Entrance.lean), [first complete high-rank clearing](BB8/InitialRank.lean), [unbounded controller strips](BB8/Selectors.lean), [odd final port](BB8/Gaps.lean), [arbitrary protected stack](BB8/Stack.lean), [mod-125 stability](BB8/Moduli.lean), and [four actual stages](BB8/Stages.lean). The residue order is 2, 1, 4, 3; the first three return, and the fourth takes the unique H0 stop.
- The top-level formal statements are **halting and the exact kind of halt**, not an exact runtime, an exact final population, the published four-level score lower bound, or the comparison with a prior machine. The latter quantitative claims are addressed separately by the mathematical paper, not asserted as results of this certificate. This is not a community leaderboard certification.

## Provenance

The construction and new controller-specific proof are for mxym's published four-clearing machine. `BB8/TM.lean`, `Bound.lean`, `CoreRules.lean`, and selected arithmetic-interface lemmas in `OddCore.lean` adapt the MIT-licensed work of **Teruhashisama**, [bb9-gt-g64-lean, commit a32b0465719aa6b3d1610cf245425b0ecc90d2a8](https://github.com/Teruhashisama/bb9-gt-g64-lean/tree/a32b0465719aa6b3d1610cf245425b0ecc90d2a8/lean4/BB9). See [the upstream license](UPSTREAM-LICENSE). The original nine-state outer controller, initial trajectory and halt theorem are **not** used. Its seven-state engine is specialized to this exact table by the construction's A/C relabeling; an old logical rule name in a comment or a theorem identifier does not change its formally checked physical transition. The remaining modules formalize the new eight-state blank orbit and controller.
