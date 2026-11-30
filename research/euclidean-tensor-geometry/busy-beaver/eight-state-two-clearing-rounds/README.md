# An eight-state binary blank-tape halter with two clearing rounds

**Scope.** This is a complete halting calculation for an eight-state, two-symbol machine, by mxym. The **seven-state arithmetic engine and its sequence-clearing lemmas are prior work**, from the champ_231 line as adapted in [Teruhashisama's P6 development](https://github.com/Teruhashisama/bb9-gt-g64-lean/blob/a32b0465719aa6b3d1610cf245425b0ecc90d2a8/docs/PROOF_CONCISE_EN.md), [Lean core](https://github.com/Teruhashisama/bb9-gt-g64-lean/blob/a32b0465719aa6b3d1610cf245425b0ecc90d2a8/lean4/BB9/CoreRules.lean). Here the outer controller is different and uses only one additional state. This machine is **not a record**. Its actual final population is strictly below that of maxilism's published rank-56 eight-state machine.

## Standard machine and certified bound

Start in A on the two-way all-zero tape, with 0 as blank. Count the final transition into Z:

```
0RD1LH_1RC0RG_1RA1RC_0LE0LD_0LF1LE_1RB1LF_0LD0RC_1RZ1LA
```

This is an ordinary table (not in tree-normal form); its first move happens to write zero. Its only halt instruction is **H0 = 1RZ**. Both the number of steps and the number of ones on its halt tape strictly exceed

```
3 ↑^(26,150,883,004) 5
```

where the parenthesized exponent is the **number of Knuth arrows**, not iterated exponentiation by that integer. The proof contains two complete sequence clearings, one length expansion, and an explicit terminating selector. It does not assert a third clearing or a leaderboard improvement.

To reuse upstream notation in the proof, interchange A and C throughout the table. The logical start state is now C and the table becomes

```
1RC1RA_1RA0RG_0RD1LH_0LE0LD_0LF1LE_1RB1LF_0LD0RA_1RZ1LC
```

All 13 A..G instructions other than C1 are unchanged from the pinned engine. In particular, its clearing steps that stop at the first C1 apply without modification. Our C1=1LH, H1=1LC and H0=1RZ are the entire external controller.

## Two clearing rounds

Take K(d₁,…,dₖ;a,b) to be logical E on the leftmost 0 just before
`1^(2b+1) 00 1^(2a) 00 (1^(2d₁)00)…(1^(2dₖ)00) 1`, with blank exteriors. Write
`E(k,R)=(10)^(2k−1)11001 [C] 1100 R` (head on the first right bit). When R=(1100)^N1 followed by blanks write E(k,N).

* At exactly **211** physical ticks from blank logical C, the whole tape is K(1,1;1,0). The original clearing lemmas merge the register to 3, then evaluate U₀(3)=18 and U₁(18)=(5·3²¹−9)/2=B₁=26,150,883,003. All-zero completion gives E(2,B₁−1).
* **E(2,N) → K(13,3,0,1^N;0,0)** in exactly **858** ticks for every N≥0. Here `1^N` inside the *sequence* means N separate entries equal to one. The tape prefix check can read only coordinates −39 through +1 relative to the C head, while R starts at +4. Its output head is −40; the whole N=0 output and the no-read window in the checker therefore prove the arbitrary-suffix assertion.
* The second sequence has length k=N+3=B₁+2=26,150,883,005. It has a single zero after the leading positive entries 13 and 3. Although this entry starts with a=0 (unlike the convenient positive-a corollary in the source), the first 13 applications of U₀ already raise b above 5. Clear the next 3 applications of U₁, skip the single zero, and clear the following ones in order using the upstream entry-clearing lemma. Before the last entry the register is at least k+1, since every application increases it by at least one. The last application of Uₖ₋₁ and its proved arrow bound give B₂≥3↑^(k−1)5. Completion produces E(k,B₂+1−k). The large-parameter guard b≥k is satisfied.

## The stopping selector, for all k≥4

For arbitrary R starting far to the right, E(k,R) reaches **Z in exactly 4k²+83k+130 transitions** from the C head, never reading R. Vertical bars below denote the head; words not displayed are untouched except for the known blank left exterior when it is specified.

1. The literal 28-tick C-to-C window is `01011001|1 → 1001|10001`. Repeating it k times (with an inherited blank at the last left boundary) changes the whole left word to `1001` and places `(1000)^k 1100 R` on the right, with C on its initial 1.
2. The literal 46-tick window `00001001|1 (C) → 1010|01100 (E)` takes this to
   `X₂ = (110)^0 1010 | 0 1² 00000 (1000)^(k−1) 1100 R`.
3. In general let Xⱼ have left `(110)^(j−2)1010` and right `0 1^j 00000 (1000)^(k+1−j) 1100 R`, in E. For 2≤j≤k, the local rule
   `1010 | 0 1^j 00000 1000 → 1101010 | 0 1^(j+1) 00000`
   takes exactly 8j+41 ticks and leaves both flanks untouched. Hence Xⱼ→Xⱼ₊₁.
4. At j=k+1≥5, the terminal no-escape window is
   `0(110)^3 1010 | 0 1^j 00000 11`. This left suffix exists also at j=5, where its leading zero is a blank. It executes exactly 10j+123 ordinary transitions through the final H0=1RZ. Its rightmost inspected coordinate relative to the original C head is at most +1. In particular the entire suffix R survives. Summing steps 1–4 gives the announced quadratic clock.

The two j-families are not extrapolations. For the C/E/H machine the verifier records the ordered list of (direction, control state) on each crossing of every tape cut. Equal crossing lists at adjacent cuts let the intervening one-cell film be duplicated or deleted, with its entrance/exit states and all surrounding tape behavior unchanged; neither endpoint head lies within this pumped cell. The input/output words differ exactly by that cell, and its visit count gives the time increment. There is a singleton j=2 and a uniform pump from j=3 for the 8j+41 rule; the 10j+123 rule pumps from j=5. This proves the two infinite families from finite witnesses, including no escape from the displayed windows.

The retained R alone contains 2(B₂+1−k)+1 ones, strictly more than B₂ since B₂>2k. The latter follows, for example, from the elementary estimate 3↑^h5≥3^(h+9) for h≥2 in the pinned proof. Each step can create at most one 1 on the blank tape, proving the same claimed lower bound for runtime.

## Strict comparison with the rank-56 **population**

Use [the prior rank-56 machine and exact score](https://github.com/maxilism/busy-beaver-research/blob/af146c4250ac4c269e180c7edd681ea92a112525/support/verification/bb-8-2/rank56/lean/Record.lean). Put f₀(x)=x+1 and fᵣ₊₁(x)=fᵣ iterated 2x+2 times on 0. Its first two phase registers are a=f₅₆²(0) and b=f₄ₐ³⁰(0), where superscripts count iterations; the final population is 16c+8b+24 for a positive third register c.

Here is a deliberately loose *upper* bound for our score. For the clearing engine at x≥j, induction gives
`Uⱼ(x)≤f₂ⱼ₊₂(x+3)` and `Wⱼ(3)≤f₂ⱼ₊₂(j+3)`. In more explicit notation those subscripts are **2j+2**. The base uses U₀(x)=3x+9 and W₀(3)=3. For the inductive step set d=2j+2. Since f_d(z)≥z+3, one Uⱼ costs at most two f_d iterations as a growth majorant. Then Wⱼ₊₁(3)=Uⱼ(Wⱼ(3))≤f_d³(j+3)≤f_d₊₁(j+3). For x≥j+1 the x+2−j iterations defining Uⱼ₊₁(x), starting from Wⱼ(3), take at most 2x+5 f_d iterations starting from x+3. Two f_d₊₁ applications there dominate them, because f_d₊₁(z)≥f_d iterated z+2 times starting from z (its first z iterations from zero reach at least z). This is at most f_d₊₂(x+3).

Round two uses exactly 13+3+N=k+13 index-≤k−1 calls. Consequently B₂≤f₂ₖ iterated 2k+26 times on 0, that is B₂≤f₂ₖ₊₁(k+12). At entry to its terminal selector, the population is exactly 2B₂+7; at most m=4k²+83k+130 new ones can be added before halting. Now a≥f₅₆(0)≥2⁵⁷−2>2k+31 (use fᵣ₊₁(0)≥2fᵣ(0)+2). The first f₄ₐ(0) is already greater than m+7 by the same bound, and the second f₄ₐ iterate exceeds B₂ by rank and argument monotonicity. Two more iterates, each at least doubling, therefore exceed 2B₂+m+7. This is strictly below the thirtieth iterate b. Thus **our actual final population < b < the published rank-56 population**. This is a score comparison, not a comparison of the machines' exact total runtimes.

## Reproduce

Run `python3 verify.py` (Python standard library). The checker verifies the table relabeling, blank entry, literal prefix/suffix behavior, both one-cell pumping witnesses, the explicit halt, and small instances of the quadratic selector clock. No simulation tries to evaluate the immense second round. The prior clearing lemma supplies it inductively; the standalone code checks the new interfaces and selector.

**Credits:** prior seven-state clearing arithmetic: the champ_231 line, reused with the P6_G64 proof sources pinned above; rank-56 machine and reference score: maxilism, based on Pavel Kropitz's M3. The eight-state controller, its two-round blank route and exact terminal-window calculation are documented by mxym. No all-literature priority claim, release, or leaderboard submission is made.
