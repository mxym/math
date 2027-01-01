# One joint original-stock price: no original Hoffman up to 772 on L+226

Zhang, Yongxian

Suppose a hypothetical rank-38 Conway graph has no ordinary 016 and no genuine 026, 121 or 230. No condition is placed on 020, 024, 125, 127, 226, 228, 337. Write N and F for the **unoriented graph-wide** numbers of true 018 and Fano axes. The following other stocks are all **original/native** (zero seven-residue): H is the number of 22-coclique indicators in the original lattice, T the genuine 123 count, E its positive-edge count, Q the genuine 446 count, and P the number of those 446s whose unique positive vertex has its two zero neighbors adjacent. Here Δ is the original 137 surplus, not its graph-wide analogue. There is a single simultaneous inequality

    21700 N ≥ 14992136 + 25064(2−2F) + 188137T + 1764172H
                   + 4753(Δ+Q) + 12887E + 1568P
                   + 294 L + 2940 Ψ + 196 B.

The auxiliary L is the nonnegative original 236 isolate budget (not the name of a branch), Ψ and B are the previously proved 042 budgets. They may simply be omitted. This is stronger than taking separate inequalities for H, T and Δ: a single original 446 already costs as much as one full surplus 137, and all these actual objects have a common budget.

* At F≤1 (including L+226), **H=0 if N≤772**, **T=0 if N≤699**, and **E=0 if N≤700**. In particular, throughout N≤699, the raw native 123 shelf is exactly the 99 station vectors, the raw native 028 shelf is entirely unit, there are no one-edge genuine native 339s, and P=0 (both the one-edge count and P are nonnegative, with sum T+E). No claim of emptiness for a nonnative Hoffman set or nonnative 123 is made.
* With F=0, the first possible N for H, T and E are respectively 775, 702, 703. Even with F≤8 they are 757, 684, 684. All thresholds are necessary, not existence results.
* At the separate integral U endpoints for F=0,...,8 (N=694,692,690,688,685,682,680,679,676), one has Δ+Q≤3,5,6,7,4,1,3,9,5 respectively. Thus at (F,N)=(5,682), where the integral interval already forces Δ=0, Q≤1. Nothing is asserted to eliminate that endpoint.

For the previously proved physical definitions and disjoint inventories, see the [137 census](../2027-01-01-native137-mass/README.md), [236 odd-positive lower bank](../2027-01-01-native236-odd-stock/README.md) and [original 028 interval](https://github.com/mxym/math/commit/4e80b0afa94d4461b321345ea7822bc7a87b119c). Explicitly, let U=C028/2−6T+E, K be the number of genuine original 236s, C a raw original count, and a subscript on a below the original atom index. Then

    Δ = C137−28U−129T+27E−154H−K,
    L = 99 c236,+ −1386 a486−48T−K,
    Ψ = 295218 a912−96T+10E,
    R = 693 a486−26T+6E+2P+4Ψ,
    B = C042/2−5107−560T+132E−14P−27Ψ−1155H−140U+3R.

L≥0 follows from actual isolate/positive-path incidences as in the above 236 theorem. The separate Ψ and B inequalities and their literal whole-rank stock meanings are those of the [original three-stock source](../2026-12-26-rank38-three-stock-whole-rank/check.py), reused in the 028 interval. Positive edge E=693 a770 and P=693 a3803 are genuine markings, not raw atom values. The 44-term rational certificate retains the multiples of Δ, L, Ψ, B, E, P and 2−2F explicitly (the latter can have either sign); all discarded inequalities have positive multipliers. Only four family absences occur. Nothing is inferred from floating-point infeasibility.

Replay: `python3 -IB verify.py /path/to/rank38-four-families.zip` or supply the path to the previous original-236 `rows.py` as a second argument. All inputs are pinned; the checker reconstructs all 221 affine coefficients and the nine integral endpoints with standard-library exact arithmetic.
