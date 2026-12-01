# A partial eight-state controller aimed at the Graham-number target

**Status: a verified intermediate construction, not a new Busy Beaver lower bound.** The standard blank start and several unbounded/framed return rules are established below. One ordinary family is still missing. Nothing here asserts that a completed standard eight-state machine halts after more than Graham's number of steps.

Research: mxym, December 2026. The motivating clearing and descent construction is [Teruhashisama/Gemini-neon's nine-state proof, fixed revision](https://github.com/Teruhashisama/bb9-gt-g64-lean/tree/a32b0465719aa6b3d1610cf245425b0ecc90d2a8). The physical partial table, the following small transducer, and the finite obstruction for its remaining port are the subject here, not a new verification or ownership claim about that prior result.

## Machine and conventions

[partial-machine.txt](partial-machine.txt) is in standard order, with two symbols per row and standard initial state A. `???` is a **design hole**, not an implicit halting instruction. The actual halting transition is `1RZ`. For concise proofs below, **interchange the names A and C** throughout the printed table. In these *logical* names the machine is:

```text
1LB1LA_1RC0LC_1RD1RC_0RE1RF_0LA0LE_???0RG_1RZ0LE_??????
```

Thus the logical start is C and the macro boundary state is A. On the two-way all-zero tape the actual first three steps are C0, D0, E0: a single 1 remains in the cell immediately left of A scanning 0. This is the corresponding initial E checkpoint of the reference sequence machine (the name E in the reference is A here). This is a **genuine standard blank bootstrap**, independent of all three holes. It does not establish the rest of the blank orbit.

## Framed rules

Positions increase to the right. Start with logical A at position 0 reading a zero. Outer tape outside displayed words can be arbitrary: the local films below never read it. An exponent on a site means repeated native steps, not a shortcut in the machine.

* **Zero immediately on the left, unbounded right run.** On the word `0 [A0] 1^r 00 y`, with any integer (r ≥ 0) and (y ∈ {0,1}), replace the whole word by `11 1^r 100`. A0, B0 write the two left ones. C1 repeats (r+1) times over those scanned ones; C0 writes the first former gap zero to 1 and D0 preserves the second zero. For (y=0), E0 returns A to that second gap zero (position (r+2) relative to the initial head) after (r+6) ticks. For (y=1), E1, E0 clear it and return A to the last new 1 (position (r+1)) after (r+7) ticks. This derivation from the C1 self-loop proves **all** lengths.
* **Exactly one 1 immediately to the left.** On `01[A0]`, the six sites A0, B1, C0, D0, E1, E0 produce `[A1]00`, without looking at the right exterior.
* **At least two ones on the left.** From `11[A0]`, A0, B1, C1, C0, D1 restore both left bits, write 1 to the old center and enter F on its right. If the two right bits were `11`, F1, G1, E0 clear both and return A to the center: `11[A0]11 → 11[A1]00` in eight native steps. If the right bits were `10`, F1, G0 actually execute `1RZ`: the final five bits are `11101` and the head is just to their right, after seven steps. No tail beyond this window is read. **Only the remaining ordinary case**, with first right bit 0, reaches the unresolved F0 in this classification.

These are statements about the listed trajectories. The warm halting film on its own does not show that the blank start reaches it. The labels `normal` and `terminal` correspond to the active special films of the [reference gadget](https://github.com/Teruhashisama/bb9-gt-g64-lean/blob/a32b0465719aa6b3d1610cf245425b0ecc90d2a8/lean4/BB9/GadgetRules.lean).

## The missing port and a finite obstruction

At the F0 site of the remaining ordinary case the proposed contract, including its left terminator, is

```text
0 1^n [F0] y  →  100 1^(n−2) 00,   n≥3,  y∈{0,1}.
```

For (y=0) return A to the old F-head cell; for (y=1) return A one cell to its left (or rejoin the ensuing A1 scan). The contract is a **target**, not a proved rule. It changes the far left boundary while preserving the arbitrarily long interior of the run.

Even the smallest (n=3,y=0) instance cannot be implemented by merely filling F0, H0, H1 at the specified strict interface. Check all (32^3=32,768) assignments of a write, a direction and one of the eight continuing states to each hole. From `0111[F0]0`, look for `1001[A0]0` with both exterior frames untouched. None reaches it without leaving the six-cell window. The same negative result holds even if one or two additional zero scratch cells are allowed on **each** side and must be restored. No tick cutoff is used: on each finite window a true halt, an out-of-window read or repetition of the exact (state, head, entire word) decides failure. Permitting extra halting entries in the holes cannot create a successful nonhalting return: any such entry would remain unvisited before a successful return and could be replaced by a continuing one.

This rules out these **bare fills at these interfaces only**. It does not rule out retiming existing transitions, a different return point, a deeper scratch region, another partial table, or an eight-state machine exceeding Graham's number.

## Reproduce

Run `python3 verify.py` in this directory. It reads the printed table, independently checks the name swap, traces the standard cold start and each local film, and reruns the exhaustive finite obstruction without third-party packages. The arbitrary-length positive proof is the C1 sweep above; the script also replays several concrete lengths.
