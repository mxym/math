# Two disjoint groups of markers must occur at rank 38

Zhang, Yongxian

This theorem assumes **only rank 38** of the Conway graph, with no absence or presence hypothesis on any family. Let

- A = A125 + L24, genuine charge-one-125 fields plus unoriented neutral 024 lines;
- G = g121 + L20 + A127 + G230, respectively true 121, unoriented 020, true 127 and true positive-charge 230;
- K = L20 + L24 + G230; B = the number of true positive-charge 337s.

The unrestricted original-coordinate certificates prove these integer inequalities:
```
A ≥ 3917                G ≥ 52
103 A + 7 B ≥ 457494    64 A + B ≥ 260240
16 K + B ≥ 3148         512 K + B ≥ 4749.
```

Thus at least one family from each of the **disjoint** sets {125,024} and {121,020,127,230} occurs. Neither the absence of 337 nor the old global upper bound on its number is needed. When all three of 020,024,230 are absent, at least 4,749 genuine 337s are necessary. In particular on the third entrance with 018 and 026, four marker families are required if 337 is absent and **five if it is present**. If 1 ≤ B ≤ 4,748 and there are exactly five, the two families in addition to 018,026,337 must be one of the same six pairs as on the [no-337 support face](https://github.com/mxym/math/commit/5260511de94890ec1e345b0533002a66f8b73967). No surviving support is claimed attained.

**Unrestricted proof.** Put A125=344 U125 and A127=344 U127 (selected true counts, not raw populations). Neutral norm 20 and 24 and charge-one norm 21 are unit by the single-site minima. For charge-two norm 30 a positive double produces charge one of norm at most 17. A negative double would produce charge three of norm at most 33, with a positive at the translated site in the equality case, impossible since the charge-three total is −33. Thus G230 is genuine.

The verifier starts afresh with the [whole-rank 221-coordinate proof](../2026-12-26-rank38-three-stock-whole-rank/README.md), whose checked source sets both absence switches false, its missing shell to zero (the name of the unrestricted option, not a shell population) and its optional 020 upper cutoff to none. The generic 10-angle exclusion concerns actual physical lines, not absence of 018, 026 or 337. The verifier explicitly refuses named absence equalities. It **does not import the mixed-subface cone**. The additional rows used are:

1. [D ≤ 141](https://github.com/mxym/math/commit/d784fb78a69681bf903606d751227e0f541cdaed), where D counts actual ordinary 016 lines, and [F ≤ 54](https://github.com/mxym/math/commit/5b00b61d218b2d4cdaddc479ad8b38553893f056), for all rank-38 palettes. The Fano independent-shore construction gives G222 ≥ 2F. Distinct ordinary lines have no absolute product 3,5,6,8 ([3](https://github.com/mxym/math/commit/eac5d31ca95e2b789fd2dd6a778a86a2e35dd204), [5](https://github.com/mxym/math/commit/c02386c5), [whole-rank degree proof and sources](https://github.com/mxym/math/commit/a71ca16304148ea382621e65b70d710c59a7c05d)). The rank-44 physical Gram trace gives the stated rank44 row: for the sum of the projectors f fᵀ on all norm-16 lines, the square trace is at least the squared trace divided by 44. The pair count identity gives 2Σb=D(D−1).
2. [At most twelve genuine 018 splits at any ordinary 016](../2026-12-29-018-angle10-saturation/README.md), independently of the other families: at most nine crossing-eleven, at most three crossing-twelve. Thus a10 ≤ 12D and Σ n(n−1) ≤ 11 a10 over these owners. The latter sum is twice the number of cost-16 side occurrences in real boxes. No true-026-free reduction to ten is used.
3. For native 028 (including its nonunit stratum), the [25 split cap](../2026-12-29-028-triangular-components/README.md) and [slope-nine triangle price](../2026-12-29-rank38-028-uniform-slope-nine/README.md) apply without any palette restriction. Hence c4 ≤ 25H and T0+U0 ≤ 21H+9z0 in the usual owner normalization.
4. Genuine A125,A127 are nonnegative, including when absent. For N actual unoriented 018s, the integer tangent (N−5000)(N−5001) ≥ 0 uses 2Σa=N(N−1) and remains valid at N=0.

Each price is a rational multiple of the constant row plus nonnegative proved rows and arbitrary multiples of true equalities. The six exact identities verify on every one of 221 coordinates, using 672 nonzero multipliers. Integer ceilings are taken **after** scaling as shown. For example the second line's first unscaled price is A+(7/103)B ≥ 10064855/2266. The verifier does not assume either W026=0 or complete opposite-edge capping, and does not use any numerical endpoint or prior ceiling on B.

Run `python3 -IB verify.py` within the complete sibling tree, or pass the pinned original atlas archive, base script and stock script as three arguments. No floating-point or optimization dependency.
