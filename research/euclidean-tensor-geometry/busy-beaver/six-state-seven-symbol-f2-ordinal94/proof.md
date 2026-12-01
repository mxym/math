# The 6-state, 7-symbol F2 modification: a blank-to-halt proof

**Research note, 2026-12-01.** The proposed one-slot modification and seed are mxym's. The comparison machine and construction family are Loader3229's. The finite-rank arithmetic extends [the Kropitz/Ligocki Ackermann core](https://www.sligocki.com/2024/05/22/bb-3-4-a14.html); the proof below handles the changed transitions, both ordinal coordinates, and the complete route, not just the two submitted finite unfoldings.

Standard initial state A, two-way infinite tape of zeros. Use the sole explicit Z halt rather than any undefined transition:
```
5LF6LB1RZ1LA4LB5LA2RA_2LE3RB1LD5RC6LF5RB2RA_3RB1LB6LC2RC4LC1LE2RC_3RB3RE6LC2RC---3RD---_5RB3RE1RB0LA6LA5LE4LC_5RB5RB5LE1LF6RC5LF---
```
The previous table differs only at F2, where it has 4RF rather than 5LE. Numbering transitions from 1, the 2,241st transition is F2 in both blank initializations. The native verifier reproduces the new step 5,997 word E(5^93 1 6^11 4 5T), where T=111150252, and at step 39,322 the exact E(1611 (6141)^93 (61)^9 4 5T). The old table at 4,178 has E(5^74 1 6^13 4 2252). E(w) always means a blank left exterior and head in E on the 0 immediately before w. After these boot events the two controllers obey identical rules: no proof path takes F2, reads an undefined slot, or writes a zero. T is a formal opaque tail, not an input to an unverified simulator.

## Universal E-word compilation

Write bar(1)=6 and bar(4)=4. For n≥0, k≥2, z∈{1,4}, any U:
```
E(5^n 1 6^k z U) → E(5^n 1 6^(k−1) 11 bar(z) U)
```
in 2n+4k+5 steps. Apply k−1 times, taking z on the first pass and 1 thereafter, obtaining E(5^n 1611 (61)^(k−2) bar(z) U). For n≥1, E(5^n 1611 U)→E(5^(n−1) 166641 U) in 2n+27 steps. Apply the k=3 then k=2 case of the first rule to its 166641 prefix: one leading 5 is replaced by appending one whole 6141 immediately after 1611. Thus E(5^n 1611 U)→E(1611 (6141)^n U).

Neither statement is an extrapolation. The bounded crossing lists for the first window separately pump a 5 in its n-axis and a 6 in its k-axis, with disjoint cuts in the same n=2,k=5 film; the singleton strips change the step counts by 2 and 4. The program treats the smaller ranks/seeds directly. The second window similarly pumps one 5 at n=3 and treats n=1,2 as bases. Matching cut lists and endpoints outside the copied cells prove the same execution on arbitrary larger strips and with no reads past the specified suffix boundary.

Define C(s,k,m;W)=`0^∞ 5^s 3^(2m+1) 2^k [A] W` with k≥1 and A reading the first symbol of W. Two current-table literal films yield E(1611U)→C(0,3,0;41U) in 31 steps, then C(0,3,0;41U)→C(1,1,15;1U) in 1,365 steps without inspecting U. In particular from blank at step **40,718** we have
```
C(1,1,15; 1 (6141)^93 (61)^9 4 5 T).
```

## The controller cut, derived from ordinary transitions

Reading 6 in A simply writes 2, moves right, and increments k. Now take z∈{1,4} at C(s,k,m;zZ). Put L=2m+1. A writes bar(z) and moves left in B. The repeated shift
```
3 2^k <B → 2^k <B 1                    (2k+1 ticks)
```
has B scanning the rightmost two on each side. For k=1 use B2,D3,C1; for k≥2 use B2,D2, a C2-left sweep, C3 then a C6-right sweep, C1. Repeating L times consumes the L threes and leaves `5^s 2^k <B 1^L bar(z) Z`.

* k≥2: B2 writes the first additional 1 while D2 and k−2 times C2 write k−1 sixes to its left. If s=0, C0 makes 3 and B6 followed by A6's converts those sixes to twos, reaching **C(0,k−1,0;1^(2m+2) bar(z) Z)**. If s≥1, C5 writes 1 and E5 scans the s−1 remaining fives left, giving **E(5^(s−1) 1 6^(k−1) 1^(2m+2) bar(z) Z)**.
* k=1,s=0: B2 and D0 leave B sweeping 1^(L+1) into threes. At bar(z)=6 the B6 creates 2 and returns A: **C(0,1,m+1;Z)**. At bar(z)=4, B4 makes 6; F3 turns all L+2 threes into ones going left, F0 creates a 5, B1 restores those threes going right, and B6 gives **C(1,1,m+1;Z)**.
* k=1,s≥1: B2,D5,D1 and the E1 sweep put E on bar(z) with left `5^(s−1)3^(L+2)`. At bar(z)=4, E4 writes 6; A3 changes each 3 to 1 on the way left, A5 crosses the old fives, A0/F0 insert two new fives, B5/B1/B6 restore the register and its final 2. Thus the z=4 result, for every s, is **C(s+1,1,m+1;Z)**. At bar(z)=6, E6 makes 4 and enters C going left. For each nearest 3 followed by u already converted sixes and 4, C3 and C6 move right writing twos, C4 reverses, and C2 moves back to the left writing sixes: that 3 and all u old sixes have now become u+1 sixes. Repeat for all L+2 threes. If s=1 the left sentinel is now blank: C0/B6/A6 give **C(0,2m+3,0;4Z)**. If s≥2 there is a residual 5: C5/E5 give **E(5^(s−2) 1 6^(2m+3) 4Z)**. These two subcases must not be conflated.

All six subcases act locally through z only. The counted sweeps establish general s,k,m. The independent checker also tests the intermediate words on 560 combinations, with a distinguishable literal tail and explicit forbidden-transition/zero-write guards.

## Well-founded semantics of 1 and 4

There exist total functions P(s,k,m) and Q(s,k,m) such that an input opcode 1 takes C(s,k,m;1Z) to C(s,k,P(s,k,m);Z), and opcode 4 takes C(s,k,m;4Z) to C(s+1,1,Q(s,k,m);Z), for arbitrary Z. Both outputs are at least m+1. Induct simultaneously in lexicographic order (s,k).

At s=0, P(0,k,m)=g_(k−1)(m), with g₀(m)=m+1, gⱼ₊₁(m)=gⱼ iterated 2m+2 times from 0. The k≥2 cut resets to k−1, evaluates its 1^(2m+2), then uses bar(1)=6 to restore k or bar(4)=4 to lift s. This gives Q(0,1,m)=m+1 and Q(0,k+1,m)=Q(0,k,gₖ(m)). Hence both grow by at least 1 and Q(0,k,m)≥g_(k−1)(m). At k=1, z=4 is already handled for all s. For z=1,s=1,k=1, the cut gives C(0,2m+3,0;4Z), so P(1,1,m)=Q(0,2m+3,0).

For s≥2,k=1,z=1, compile the E-word above. Starting from C(1,1,15), evaluate the opcode prefix
```
1 (6141)^(s−2) (61)^(2m+1) 4,
```
leaving Z untouched. Each 6141 at offset (u,1) uses (u,2) twice for 1 and 4, ending its final 1 at (u+1,1). Thus the repeated blocks reach (s−1,1). The 61 pairs increment k and evaluate 1 at that successive finite rank, with first coordinate s−1 throughout. The final 4 raises s and resets k, exactly the target (s,1). All invoked nontrivial opcodes are at smaller lexicographic ranks. There are 2m+1 increasing 1 calls after the initial build, so the output exceeds m.

For s≥1,k≥2, the k≥2 cut plus E compilation yields these precise prefixes, starting from C(1,1,15):
```
k=2:  1 (6141)^(s−1) 1^(2m) bar(z)
k≥3:  1 (6141)^(s−1) (61)^(k−3) 6 1^(2m+1) bar(z).
```
For k=2, the two 1s of the E(5^(s−1)1611...) prefix are taken from 1^(2m+2). For k≥3 the E-compile takes its z=1 from that same run and transforms it into 6. The 6141 blocks reach (s,1); the remaining 6 moves and 61 pairs reach (s,k−1) before the final repeated 1s. All calls are lexicographically lower. bar(1)=6 restores k; bar(4)=4 at (s,k−1) goes to (s+1,1). The repeated 1s start from a register at least 15 and give ≥2m+15, so both outcomes exceed m. For the outstanding P(1,1,m) case, gᵣ(0)≥r+1 by immediate induction, so Q(0,2m+3,0)≥g_(2m+2)(0)≥2m+3. This completes the simultaneous induction.

The word at tick 40,718 now has a full trajectory. After its first 1 and all 93 copies of 6141, s=94,k=1; after nine 61 pairs, s=94,k=10. Its 4 yields **C(95,1,M;5T)** for a finite M. A5 writes 5 and moves left in A to the last 2; A2 writes 1 and moves right to Z. This two-tick halt neither reads nor changes T. It is not the verifier's separate terminal template for k=0 or 1 in an E-word.

## Calibrating the parameter 94

Use the [wiki's stated Wainer convention](https://wiki.bbchallenge.org/wiki/Fast-Growing_Hierarchy): f₀(n)=n+1, f_(α+1)(n)=f_α iterated n times from n, (ωs)[n]=ω(s−1)+n (s≥1), (ω²)[n]=ωn. On n≥2 the functions are nondecreasing in argument, and ranks are nondecreasing when extending a fixed ordinal by a finite successor. These restricted monotonicities follow immediately by joint induction on each row's finite tail and then s, including the diagonal limit rule. No across-all-ordinals pointwise monotonicity is assumed.

Claim P(s,k,m)≥f_(ωs+k−1)(m) for m≥2. For s=0 use the g recursion: starting at zero the first m calls reach at least m; the next m calls dominate f_(k−1) iterated m times by inductive comparison. (Before reaching m only g's unconditional unit growth is needed.) For s=1,k=1, g_(2m+2)(0)=g_(2m+1)²(0); its first iterate is ≥m, and the second dominates f_(2m+1)(m)≥fₘ(m)=f_ω(m). For s≥2,k=1, in the 2m+1 successive pairs, the m-th call has k=m+1, register ≥15+(m−1)≥m. By the lower-row induction it returns ≥f_(ω(s−1)+m)(m)=f_(ωs)(m). Later calls, including final 4, cannot undo the growth. For s≥1,k≥2, there are at least 2m calls at (s,k−1) from a positive seed; the first m get to ≥m and the next m dominate f_(ωs+k−2)^m(m) as required.

Before the final 1 of the 93rd block 6141, we have (94,1) with register >94: each earlier block already has three increasing 1/4 calls and the initial register is 15. That call therefore returns at least **f_(ω·94)(94)**, equal to f_(ω²)(94). All following 61 and 4 calls further increase the register. At halt, the 2M+1 threes alone exceed this number; every nonzero final symbol requires at least one physical step from blank. Hence **S(M), Σ(M) > f_(ω²)(94)**. The [listed baseline](https://wiki.bbchallenge.org/wiki/Champions) was Loader3229's >f_(ω²)(75), marked not independently verified, on 2026-12-01. These two lower bounds alone do not compare the actual trajectories.

## Reproduction

Run the accompanying Python 3 verifier. A literal interpreter starts from blank; the isolated-window checker certifies the two-dimensional, one-dimensional, and finite bootstrap transfers; separate endpoint and opacity tests cover the six controller cases. The proof in this document supplies the arbitrary-tail lexicographic induction and the FGH calibration. No official leaderboard recognition or formal proof-assistant verification is claimed.
