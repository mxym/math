# An eight-state binary blank halter with a tower-sized clearing rank

**Result (mxym).** On the standard all-zero two-way tape, starting in A, this ordinary eight-state two-symbol machine eventually takes its unique halt instruction, H0=1RZ:

```
0RD0RH_1RC0RG_1RA1RC_0LE0LD_0LF1LE_1RB1LF_0LD0RC_1RZ0RD
```

Set
```
W₀ = 1212,     Wᵢ₊₁ = 15 · 3^((3Wᵢ+4)/2) − 3,
t = 13,075,441,500,     m = (3Wₜ+2)/2.
```
Both the final number of ones and the number of steps strictly exceed **3 ↑^(m−1) 5**, where m−1 is the *number of Knuth arrows*, and m > 3 ↑↑ (t+1). The machine actually clears m positive entries rather than merely constructing or visiting a tape of that length. Its actual final population lies strictly between that of [our earlier two-round halter](https://github.com/mxym/math/tree/78956aa15f2fcbbc3e13280efe5daf07aab8aa12/research/euclidean-tensor-geometry/busy-beaver/eight-state-two-clearing-rounds) and that of [maxilism's rank-56 machine](https://github.com/maxilism/busy-beaver-research/blob/af146c4250ac4c269e180c7edd681ea92a112525/support/verification/bb-8-2/rank56/lean/Record.lean). **Not a record.** The intermediate exponentiation countdown is not a third full Ackermann-level clearing. The runtime statement is a lower bound, not an exact runtime or a ranking by runtime.

## Notation and reused engine

Swap A and C in the standard table. The logical initial state is C and the table becomes
```
1RC1RA_1RA0RG_0RD0RH_0LE0LD_0LF1LE_1RB1LF_0LD0RA_1RZ0RD
```
The seven-state tape arithmetic comes from champ_231, as used in [Teruhashisama's P6 development](https://github.com/Teruhashisama/bb9-gt-g64-lean/tree/a32b0465719aa6b3d1610cf245425b0ecc90d2a8). We reuse the [core rules](https://github.com/Teruhashisama/bb9-gt-g64-lean/blob/a32b0465719aa6b3d1610cf245425b0ecc90d2a8/lean4/BB9/CoreRules.lean) up to, not including, logical C reading 1. Its [odd-tail rules](https://github.com/Teruhashisama/bb9-gt-g64-lean/blob/a32b0465719aa6b3d1610cf245425b0ecc90d2a8/lean4/BB9/GadgetRules.lean) are used below. We do not reuse the P6 outer controller or its global halt theorem.

R[p,q,…] is logical E on blank 0 immediately before the right-hand raw runs `1^p 00 1^q 00 …`, with blank left exterior. Cⱼ[p,q,…] has the same right runs, head C on the first right-hand 1 and left word (far→near) `(10)^(2j−1)11001` for j>0, or `1001` for j=0. In a list of runs, write **2×n** for n consecutive runs of length two, including no run if n=0. A zero entry represents an empty run; it really adds a two-zero separator. Writings of whole finite tapes have blank exteriors unless explicitly ending in an arbitrary tail.

The canonical core input K(d₁,…,dⱼ;a,b) is R[2b+1,2a,2d₁,…,2dⱼ,1]. MCS merges a into the register by b↦b+3a. A positive digit at index j (zero-based) applies Uⱼ to the register once per unit; the earlier digits are zero and the required register bound is b≥j. Explicitly U₀(x)=3x+9; W⁰(3)=3, Wʲ⁺¹(3)=Uⱼ(Wʲ(3)), and Uⱼ₊₁(x) iterates Uⱼ exactly x+2−j times on Wʲ(3) when x≥j+1. Here Wʲ(3) is upstream's seed sequence, unrelated to our Wᵢ. Each Uⱼ increases its argument by at least one. Exhaustion at j entries and register B≥j gives Cⱼ[2,2×(B+1−j),1] by R4x.

## Exact transfer rules

1. **External 2-run selector.** For q≥2 and any suffix behind the first two bits of its run,
   ```
   C₀[2,q,…] → R[8,q−2,…],
   Cₖ[2,q,…] → R[1,2×(k−1),9,q−2,…]        (k≥1).
   ```
   The clock is 33+8k. The checker verifies k=0 and the k=1,2 films from an untouched right tail. In the k=2 film, the four cells starting at offset 1 in the bounded input have identical ordered state/direction crossing lists at both ends, with neither endpoint head in those cells. Duplicating this strip adds input `1010`, output `0011` and eight ticks; splicing at that location proves every k≥1. Likewise a single finite 20-tick film from **`011001|111` in C terminates in Z**, inspecting no exterior. Every Cₖ[p,…] with k≥1 and p≥3 has this window.
2. **Even or odd register word.** Before raw E with positive front run p and gap of 4+2j zero bits followed by `11Z`, if p≥2j+1 the local proof of R23 applies without needing p odd. START, FWS(2j+1), TURN, BWS(j), FINB produce the raw word `1 00 (1100)^j 1^(p+5−2j) 00 Z`. The parity condition in the canonical statement only reinterprets the final raw run as a register. In particular a remaining raw digit d≥2 at j=0 gives front p↦3p+16 after the usual MCS and leaves d−2.
3. **One-bit residual.** Suppose raw E has front 2b+1, then a gap of 4+2j zeros, a solitary 1, and a next run d≥2. If the gap between that solitary 1 and d is four zero bits, M5_to_Ecfg gives Cⱼ[2,2b+6−2j,d−2,…]. If there are only **two** zero bits, the result is Cⱼ[2b+8−2j,d−2,…]. For the latter apply START,FWS(2j+1) to reach F with nearest-left `0(01)^(2j+1)`, right `1^u 00 1 00 11Z`, u=2b+3−2j. EAT_1 and FWS(1) leave nearest-left `0011(01)^(2j)` and right `1^(u+2) 00 11Z`. TURN leaves nearest-left `1(01)^(2j)` and right `10 1^(u+5) 00 Z`. FIN puts C on the first bit of the run of length u+5=2b+8−2j. See also the native interface checks below.
4. **Even terminal with six-zero gap.** For even p≥2, raw E with right `1^p 0^6 1` reaches R[2,3,2×(p/2),1]. START and FWS(3) give F with nearest-left `0(01)^3` and right `1^p 00 1`. TURN4, FWZS(p+2), END2 give F with nearest-left `(01)^(p+1)1(01)^2`, right `101`. BWS(p/2) leaves nearest-left `0110101`, right `10(1100)^(p/2)1`. Peel nearest-left `01101` by a fixed nine-tick window, prefixing `11100` after the right-hand `10`. The six-tick edge on remaining `01` returns to E and gives the asserted raw encoding. Both small windows are isolated in the checker.

## The whole blank route

At precisely 211 ticks, blank logical C reaches K(1,1;1,0). MCS gives register 3; U₀(3)=18 and U₁(18)=(5·3²¹−9)/2=26,150,883,003. Exhaustion gives C₂[2,2×N,1] with N=26,150,883,002. Rule 1 then yields R[1,2,9,0,2×(N−1),1]. The first 2 merges to register 3; four U₀ give 603 and a solitary residual 1, since 9=2·4+1. The four-zero case of rule 3 gives Q(1212,N−2), where
```
Q(W,n) = C₀[2,W,0,2×n,1].
```

For n≥2 and W even ≥4, Q(W,n)→Q(W′,n−2). Indeed rule 1 yields R[8,W−2,0,2×n,1]. MCS makes its front p=3W+2 with a six-zero gap. Rule 2 with j=1 yields R[1,2,3W+5,0,2×(n−1),1]. Merge the 2 and apply j=0 exactly (3W+4)/2 times, each time applying p↦3p+16, starting at p=7. The odd digit now has a lone 1. The four-zero lane of rule 3 gives W′=15·3^((3W+4)/2)−3, even again. Thus the countdown executes exactly t=(N−2)/2 iterations. Since W₀>3 and W′>3^W, Wₜ>3↑↑(t+1).

At n=0 the next merge produces raw `1^(3Wₜ+2) 0^6 1`. Rule 4 gives R[2,3,2×m,1], where m=(3Wₜ+2)/2. One MC gives R[5,2,2×m,1], namely **K(1,…,1;1,2) with exactly m positive entries**. The usual merge gives register 5; evaluating all m digits, the i-th starting register is ≥5+i. By the prior U_lower lemma on the last digit B≥3↑^(m−1)5. Exhaustion gives Cₘ[2,2×L,1] with L=B+1−m.

Apply rule 1 to produce R[1,2×(m−1),9,0,2×(L−1),1]. Merge the first 2, evaluate the remaining m−2 unit digits and four units from the odd 9; the terminal solitary 1 has the four-zero lane. At j=m−2 and resulting register B*, rule 3 gives Cₘ₋₂[2,W*,0,2×(L−2),1], W*=2B*+6−2j≥4. One more application of rule 1 yields R[1,2×(m−3),9,W*−2,0,2×(L−2),1]. As before, the odd 9 reduces to a single 1 with a register B″, now at j=m−4. The *two*-zero lane gives **Cₘ₋₄[Y,W*−4,0,2×(L−2),1]**, Y=2B″+8−2j≥3. Its `011001|111` window takes 20 ticks through H0 while preserving all the distant 2-runs. Hence final population ≥2(L−2)+1=2B−2m−1>B; the strict inequality uses B>2m+1 (immediate from the last arrow bound for this m). Each step from blank writes at most one additional 1.

## Strict final population comparisons

*Earlier two rounds.* Put k=26,150,883,005. The earlier machine's big clearing uses k+13 U calls from register ≤5, the i-th index at most i (numbering from 0), and ends with register B₂. For x≥j+1, Uⱼ₊₁(x)≥Uⱼ(x): Wʲ(3)≥j+3, each iteration adds at least one, so the penultimate value in its defining iteration is ≥x+4. Each Uⱼ is nondecreasing in its register. Our first k+13 unit calls have indices 0,…,k+12 and dominate the earlier register call-by-call. One more call at least doubles B₂ since Uⱼ≥U₀ on this domain. There remain more than 4k²+83k+137 calls (m already exceeds a tower of height t), each adding ≥1. Thus our eventual score >B exceeds even the earlier upper bound 2B₂+7+4k²+83k+130. This compares populations, not timers.

*Rank-56 reference.* Let Tₕ=3↑↑h. W₀<T₃ and W′<3^(3^W) give m<T_(2t+4). In the reference hierarchy f₀(x)=x+1, fᵣ₊₁(x)=fᵣ iterated 2x+2 times on 0. Set a=f₅₆²(0). Since f₂(x)=2^(2x+3)−2≥3^x and f₃(x)≥T_(2x+1), f₅₆(0)≥2⁵⁷−2>2t+10 implies a>10m+100. Let F=f_(2m+3)(10m+100). Each of B,B*,B″ is obtained by fewer than m+6 calls of index ≤m from a seed ≤5. By the [previously proved growth majorant](https://github.com/mxym/math/blob/78956aa15f2fcbbc3e13280efe5daf07aab8aa12/research/euclidean-tensor-geometry/busy-beaver/eight-state-two-clearing-rounds/README.md), Uⱼ(x)≤f_(2j+2)(x+3); from an argument ≥max(m+10,x), two f_(2m+2) steps majorize each call. In the definition of F there is room first to reach m+10 from 0, then for all these steps. In particular B,B*,B″≤F. Immediately before its 20-tick exit our machine has ≤2m+10 left ones, Y≤2F+8, W*≤2F+6 and ≤2B+5 ones in the remaining suffix. The halt tape has <20F ones. But f_(4a)(0)>10m+100; the second iterate from 0 exceeds F by monotonicity, and subsequent iterates at least double. Our score is therefore <f_(4a)^30(0), itself strictly below the reference population 16c+8b+24 where b=f_(4a)^30(0).

## Reproduction

Run `python3 verify.py` (standard library). The finite windows certify the new 2-run selector, its four-cell pump, H0 termination, and even-terminal edges. Additional direct simulations test the even terminal, both types of singleton fold, and the generalized R23 against short parameters and nontrivial tails. Only the inductive derivations extend those latter checks to the enormous arguments. No claim of formal Lean verification of this new complete machine, no claim of literature-wide priority, and no release or leaderboard submission.
