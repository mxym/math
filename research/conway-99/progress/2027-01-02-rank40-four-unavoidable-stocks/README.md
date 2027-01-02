# Rank 40: four genuine stocks cannot all vanish, even with arbitrary 016 and 337

Zhang, Yongxian

At original station rank 40, on **every** palette of a hypothetical SRG(99,14,1,2), let Nabc denote the number of genuine signed-unit fields of the given type. For each neutral type count both orientations; at positive charge use the indicated orientation once. Then

    66 N016 + 3 N024 + N026 + 10 N121 + 8 N125 ≥ 26,550 + 3 N020.

In particular the [unrestricted ordinary-axis cap](../2027-01-02-rank40-complement-ninety-four/) gives N016≤188, and therefore

    3 N024 + N026 + 10 N121 + 8 N125 ≥ 14,142 + 3 N020.

At least one of 024, 026, 121 or 125 is present. Equivalently the entire tracked support cannot lie in **{016, 018, 020, 127, 226, 228, 230, 337}**, or in any subpalette of this set. Neither 016 nor 020 nor 337 is assumed absent. If raw 016 and 026 happen to vanish then N121=0 as well, giving 3 N024+8 N125≥26,550+3 N020. A rank-40 graph with only N125 among the four unavoidable stocks would need at least 1,768 positive 125 fields even before accounting for N020; this is a conditional count, not an additional exclusion.

The price is an identity on the 139 original [rank-40 three-station coordinates](../2026-12-21-rank40-42-original-three-station/). Its target is the first displayed left side minus the right side; it is identically the sum of 35 original nonnegative rows with positive rational coefficients and six unrestricted color identities. Each color identity is reconstructed from the underlying atom coefficients and checked to be an equality in the unrestricted table. The population of each unit type is 50 times its original per-extension U coordinate; no raw-337 identification or zero-capped atom is needed. In particular N026 is the genuine count, not raw G026. No 018 pair-angle classification, shell deletions, numerical decision, or new rank-38 input enters.

Run `python3 -IB verify.py`, optionally passing the original three-station data directory. Python standard library only; both upstream objects are hash-checked before recomputing every rational coefficient.
