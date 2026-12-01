# A direct comparison with Loader3229’s specific 6-state, 7-symbol table

This supplement proves a statement about **two particular blank-to-halt runs**, not about the value of BB(6,7), independently verified status, or acceptance by a leaderboard. Write τ for actual physical transitions through the first Z halt and σ for final nonzero cells. For mxym's F2=5LE modification and Loader3229's F2=4RF table,
```
σ_new > τ_old ≥ σ_old,      τ_new ≥ σ_new > τ_old.
```
The argument is an author-checked consequence of the [pinned blank-to-halt and controller proof](https://github.com/mxym/math/blob/e1e79b69594477e05f3ea1a1993aaf2f90130a93/research/euclidean-tensor-geometry/busy-beaver/six-state-seven-symbol-f2-ordinal94/proof.md). It has not been independently reviewed as a complete comparison or formalized in Lean. Comparing the published *lower bounds* 94 and 75 would not imply the displayed inequalities.

## Old run: exact terminal form, hence a physical clock upper bound

Use the notation C(s,k,m;W), E, P and Q from the pinned proof; in particular the state A in C reads the first symbol of W. An E-word compiles to a genuinely local stream of 6, 1 and 4 commands. A command 6 raises the finite rank k by one, 1 preserves (s,k) and increases the register m, and 4 increases s, resets k to one and increases m. Both old and new tables agree everywhere except F2, which is never taken after their respective E pivots.

The old table at tick 4,178 has E(5^74 1 6^13 4 2252). By E compilation, or by the attached literal all-blank replay, it reaches at tick **28,342**
```
C(1,1,15; 1 (6141)^74 (61)^11 4 · 2252).
```
The new table at tick 40,718 reaches the corresponding program with 93 four-command blocks, 9 pairs and tail 5·111150252. Both replays check the entire tape, head and state.

Let (75,1,R) be the common register after the leading 1 and the first 74 blocks. On the old run the eleven 61 pairs and 4 now yield **C(76,1,M;2252)** for a finite M. M>94: the initial register is 15 and each earlier 6141 block contains three strictly increasing register commands. Old A2 writes a 1 and enters Z in one step. Thus its final nonzero count is exactly
```
σ = 76 + (2M+1) + 1 + 4 = 2M+82.
```
Starting at 4,178 the support is contiguous and the whole proved suffix uses no zero-writing instruction. Indeed the E films and all six C cuts avoid the only zero-writing slot E3, including their arbitrary repetitions, and the terminal A2 writes 1. Therefore support can only grow, and the head of every later configuration before halt is within the final interval or one adjacent cell on either side. Before the first halt two active configurations cannot be identical: determinism would give an infinite repeat. On the original absolute-coordinate tape the number of such configurations is at most 6(σ+2)7^(σ+2), since outside that fixed final interval and its two neighbors all cells are zero. Consequently
```
τ_old ≤ 4,178 + 6(σ+2)7^(σ+2) < 7^(2σ).
```
For the last strict inequality σ≥100 suffices (the left multiplier plus the additive constant is then smaller than 7^(σ−2)). This is deliberately crude: it requires no old exact runtime formula.

## Monotonicity needed for a genuine computation comparison

For each fixed s≥1 the register Q(s,k,m) after opcode 4 is strictly increasing in m and nondecreasing in k. Here is a direct proof from the full grammar (monotonicity of P in m is not needed). Q(s,1,m)=m+1. For j≥1 the grammar for opcode 4 at rank j+1 gives
```
Q(s,j+1,m) = Q(s,j, P(s,j,·) iterated (2m+δ) times from B_(s,j)),
```
where δ=0 for j=1, and δ=1 for j≥2; B_(s,j)≥15 is a fixed register from the prefix independent of m. This formula is exactly the k=2 and k≥3 alternatives in the cited proof, with the last opcode 4 still to be run. All P(s,j,z)≥z+1. Hence the input to the outer Q is strictly increasing in m and ≥15+2m>m. Inducting in j proves strict increase in m, and gives Q(s,j+1,m)≥Q(s,j,m) by the established increase for rank j.

## New run: a nested copy of the old stream and a strict clock comparison

The new top-level program shares the first 74 blocks but has nineteen more. In the **first** extra block, after its 6,1,4 commands the coordinates are (76,1); call the register x. Already x>94. The final 1 of this block evaluates P(76,1,x). By the s≥2, k=1 clause of the full grammar, this evaluates, from the same initial C(1,1,15), the internal stream
```
1 (6141)^74 (61)^(2x+1) 4 .
```
Thus the machine actually executes the old stream through the common prefix **and all eleven old pairs**, not merely another stream of a similar growth class. Suffix opacity permits comparing these logical computations with different still-unread tails. Since 2x+1>11, at the internal final 4 the new k and m strictly exceed their values at the old final 4; the first coordinate is 75 in both cases. By the Q monotonicities just established the completed block has register y>M.

In the **second** extra block the 6 following that completed block raises k to two. Its 1 evaluates P(76,2,y), at least f_(ω·76+1)(y) by the calibrated lower bound in the pinned proof. In the same Wainer convention this is at least f₃(y) for y≥3: drop the last successor at y≥2, then use f_(ωs)(y)=f_(ω(s−1)+y)(y) and monotonicity in the finite successor tail for each of the 76 rows, ending with f_y(y)≥f₃(y). No global ordinal-index monotonicity is being presumed.

Here f₁(n)=2n and f₂(n)=n·2^n. Since y>M>94, f₃(y) is f₂ iterated y times from y and
```
f₃(y) ≥ f₂(f₂(y)) > 2^(y·2^y) > 7^(4M+164) = 7^(2σ).
```
For example y·2^y ≥ 32y > 12M+492, while 7<2³. Subsequent *completed* commands never decrease the register. The 2m+1 terminal threes alone therefore give σ_new>7^(2σ)>τ_old. From an all-zero tape each step can add at most one nonzero, so τ_new≥σ_new. The same fact gives τ_old≥σ_old.

## Reproduction and scope

Run `python3 replay.py` in this directory. It performs literal old/new boot replays, checks the differing transition, the exact opcodes, the old terminal A2 action and the two lossless old milestones. It does not pretend to simulate either enormous complete run. Their termination, program semantics and no-zero-write invariant are proved in the pinned source; the inequalities above supply the additional comparison. Original comparison machine: Loader3229. F2 modification and comparison: mxym. No leaderboard submission, proof-assistant result, or external review is claimed.
