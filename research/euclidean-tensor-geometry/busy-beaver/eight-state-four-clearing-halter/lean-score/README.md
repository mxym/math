# Strictly stronger formal score bound for the same four-round BB(8) machine

**This is a bound improvement, not a new transition table or a fifth round. It does not prove a runtime greater than Graham's number.**

For the [exact previously certified eight-state machine](../lean/README.md), set

- $J_0 = 26{,}150{,}883{,}002$;
- $J_{i+1} = 3 \uparrow^{J_i-1} 18$, where the superscript is the **number of Knuth arrows**.

Starting in A on the standard all-zero two-way tape, it halts with **at least $J_4+1$ ones** after **at least $J_4+1$ native steps**. The old [manuscript bound](../proof.md) used seed 26,150,883,001 and right argument 5. [`BB8.Sharp.improves`](Score/Result.lean) proves the new sequence strictly exceeds the old sequence at every index, including 4. Neither an exact runtime nor optimality is asserted.

### Why the improvement works

The actual initial register of each high-rank clearing is at least 17. For residue 2 the proof reconstructs the exact four-unit input giving register 603 and next raw front 1211. The last U evaluation at depth $k-1$ has argument at least $k+15$, hence output at least $3 \uparrow^{k-1} 19$. The step from right argument 18 to 19 provides a factor of at least three, enough to pay for the rank loss on return. On the last round the proof follows an explicit untouched suffix through H0 and transfers its marked cells to the ordinary integer tape. A single primitive transition can create at most one 1.

### Reproduce

Keep this directory adjacent to [`../lean`](../lean/). That local package is the only Lake dependency; both use Lean 4.36.0. No mathlib, Python or external simulation is used.

```sh
lake build
lake env lean Score.lean
```

[`BB8.Sharp.blank_score_strict`](Score/Result.lean) is the joint theorem about the actual halted output tape and the runtime of that **same run**. Its axiom report is `[propext, Classical.choice, Quot.sound]`; the strict-improvement lemma reports `[propext, Quot.sound]`.

Construction and strengthened bound: **mxym**. This extension imports the previously documented [Teruhashisama MIT arithmetic engine and attribution](../lean/README.md#provenance). It does not assert community recognition or a solution of the greater-than-Graham BB(8) target.
