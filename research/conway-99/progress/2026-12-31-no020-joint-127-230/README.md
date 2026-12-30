# Missing 020 forces at least 701 genuine 127 and 230 fields combined

Zhang, Yongxian

At station rank 38, suppose only that genuine 020 is absent. Then the sum U=344 U127+G230 of the actual 127 and 230 counts is at least **701**. There is no absence or positivity assumption on ordinary 016, 018, 026, 121, 125, 226, 228, 024, 230 or 337. In particular, the statement permits both 016 and 226. This strengthens the positivity implication of the [three-family disjunction](https://github.com/mxym/math/commit/378098afa8192ddb5dc5cb235f62551cae93d0b4).

Suppose U≤700. In the unrestricted 221-coordinate source let J be the number of original-native Hoffman 22-sets, N the number of unoriented genuine 018 axes and G the number of positive-charge genuine 226 fields. The three preliminary certificates yield **J≥18, N≥2615, G≤1752**. Their stored identities use 1000−U as a formal row, not an assumption: replace it by 700−U and subtract exactly (700−1000) times its nonnegative multiplier from each certified floor before rounding upwards. All other rows retain their signs. No 127-absence rows, 016-absence rows, clean-226 equalities or no-337 equality are used.

Since J≥18, the [unrestricted Fano-pair theorem](https://github.com/mxym/math/commit/e38a0bf6d864048a60842f65cbd75b606688b659) requires any two Fano axes to have absolute product four. Their corresponding signed difference has norm 20 and is unit (a double would shift to charge-one norm at most 15). Thus no 020 implies F≤1. By the [hereditary native theorem](https://github.com/mxym/math/commit/ac45d91d4adca9a3b9e23a92fc7943f719d893e0), select fifteen independent centered native indicators. With V their span, T the sum of normalized rank-one outer products of all real 018 axes, m their contact incidence count, and τ=tr(P_V T), write s=15, d=44−s, α=7/44 and **β=7/18**. Ordinary 016 and hence angle 10 remain allowed. Use the high-angle refund instead of a uniform angle-7 assumption: in each group of n singleton axes of shared native label and common projection w, let h count positive angle-10 pairs. Other signed inner products are ≤7, since angle 8 forces 020 and angle 9 is impossible. Thus n‖w‖²≤(7n+11)/18+h/(3n). For any positive integer k, h/n≤(k−1)/4+h/(2k): when n<2k insert h≤n(n−1)/2 and use (n−k)(n−k−1)≥0. A pair belongs to at most one group, so Σh≤a10≤12D≤1692 by the unrestricted original source. There are at most s groups; each rectangle contributes at most 7/9 for two axes and consumes two genuine 226s. Taking k=15 gives τ≤βG+(1−β)s+363/10; separately m≤2G by the [contact rectangle theorem](https://github.com/mxym/math/commit/09bdea30b8c4e3e4037150b545a5b80fa0b65510).

Set L=2615, K=1752, σ=[25s(s−1)−18 ceil((5s²−27s)/18)]/484. Let b₀=(1−β)s+363/10, M=(d tr(T²)−N²)/(d−1). For the exact pairs (t,u)=[(340, 1), (360, 1)], set z=44t/s, x=u(1−α)t/(4σ), A=L−z−dx≥0. The necessary linear row is
```
(d−1)M +2(βA+2dxα)G +2(βK+b₀)N +zt+dx²σ−2βKL−2b₀(z+dx)≥0.
```
This follows from the coupled trace inequality by completing the square in τ, the two distinct ceilings on τ and m, and βNG≤β[LG+K(N−L)]; see the [coupled-frame derivation](https://github.com/mxym/math/commit/b4d92dccbf453ec1de0f7890293ba619b3fef937). The terminal strict certificate contradicts U≤700. It uses no 028 split-refund rows, nor any restriction on the native 123 count.

**Replay.** Run `python3 -IBu verify.py` in a full checkout, or pass the six atlas/source inputs specified in the preceding coupled proof. Four original-coordinate identities have 540 nonzero multipliers. No floating-point solver is needed.

The preliminary 44-dimensional Welch row is 324N+2Σ j²a_j−(324/44)N²≥0, from Cauchy–Schwarz on the real 018 frame; no orthogonality assumption is used.
