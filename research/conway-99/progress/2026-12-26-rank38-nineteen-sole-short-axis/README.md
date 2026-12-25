# A sole short exchange among nineteen genuine rank-38 sources is 10, 12, or original-native 14

Zhang, Yongxian

Work at any nonadjacent positive pair P of a hypothetical rank-38 Conway 99 graph. Among any nineteen distinct genuine 337 fields at P, if exactly one exchange is short (radius at most 18), its radius is **10, 12, or 14**. In the last case its difference is a genuine unit, original-native 028 axis. There are no color exclusions in the theorem. The previously proved [mixed-hat ledger](https://github.com/mxym/math/commit/26b0b4cab0a6bac56fec6c6816c30e611d569983) shows that not one of these nineteen can be bad. Here we classify the remaining all-good case, not arbitrary pairs unaccompanied by seventeen mutually long witnesses.

At any root let N be its number of physical short pairs and X the number of its pairs of radii ten, twelve, or fourteen with original-native difference at fourteen. The condition on nativity applies only at fourteen. For any m-element selection, **3N+X ≥ 4m−72**. Thus for whole-graph totals,
~~~
                       3N + X ≥ 4B − 299,376.
~~~
This is a tradeoff in genuinely different costs, not a lower bound for X or a nonexistence result by itself. For example an independently established B≥76,801 or B≥91,122 gives right-hand side 7,828 or 65,112 respectively. No bound on the inventory of all 020 or all 024 is substituted for a bound on the number of their rooted uses.

## Physical and residue constraints

Delete either endpoint of the unique short edge. The two transversals of eighteen are both long. Write W and W' for the sums of their pair excesses r−19, each lying between 0 and 6 for a long pair. Both are at most 44 by the [all-color long-eighteen theorem](https://github.com/mxym/math/commit/4d5548d86879125c336c6c4e3d4cf07bf07bc21f). For all nineteen, write L for the sum of physical excesses including the sole short pair, and V for the sum of their least residues in 0..6. The [positive-pair physical ledger](https://github.com/mxym/math/commit/90192cc1292fc874d2fc74e13051d9da7da40d02) bounds L by 36: with no bad hats, its general expression is 14 binom(m,2) less the minimum of the sum of balanced pair counts on the four groups of 4,20,20,51 sites with populations j, 16m−j, 8m−j, 9m+j. Since r=7..18 on the short edge, V−L is either seven or fourteen, in particular V≤50.

Each long eighteen occupies six orthogonal native projective lines with at most one outsider. Use the complete frame model from [the all-color long-eighteen proof](https://github.com/mxym/math/commit/4d5548d86879125c336c6c4e3d4cf07bf07bc21f). In digit coordinates the six positive orientations are 2e_i, opposites 5e_i. Each field has squared digit sum 4 modulo seven, and the least residue of r−19 equals the least residue of 4 times the ordinary digit product. On each line orient the majority positively and let p_i,q_i denote the two populations; p_i≥q_i, p_i+q_i>0. Their contribution to W is Σ[(p_i+q_i)(p_i+q_i−1)+3p_iq_i]. Any off-line x adds Σ(p_i x_i+q_i(−x_i mod 7)). The checker enumerates all six populations, minority signs, and optional genuine off-frame *residues*, using only coordinate permutations and these sign choices. This is a relaxation: having a legal residue does not establish a field exists.

Add the nineteenth residue x, allowing on-frame, off-frame and repeated oriented labels. For each possible removed old residue u in the first transversal, put h=(4u·x mod 7) in 0..6, and let row(u) be the sum of weights from this chosen copy to its other seventeen members. Exactly
~~~
           W' = V−h−row(u),      L = V + r−19−h.
~~~
Test W'≤44, L≤36 and r−19≡h (mod 7). Radius seven between equal oriented residues cannot occur: it would be an original-native norm-14 difference, whose absence at rank 38 is the [short-circle native constraint](https://github.com/mxym/math/commit/93d069229816466d4c78f69d180371faecbb9bad). No actual nonnative Fano is discarded on this ground. Here is the complete resulting relaxation:

|r|unordered (W,W') and V|
|--:|---|
|10|(38,41):48; (40,43):50; (42,42):47; (44,44):49|
|12|(36,38):42; (38,38):42|
|14|(36,36):42; (38,38):42|
|all others|none|

Radius eight in particular passes the first transversal and integer L test only at (38,45); the second transversal rules it out. At fourteen all surviving u,x are the very same finite vector, so the genuine ±1 field difference of norm 28 is original-native. The (44,44) entry at ten is further impossible: the two actual good transversals have the same physical sum by the [boundary-sum uniqueness theorem](https://github.com/mxym/math/commit/4d5548d86879125c336c6c4e3d4cf07bf07bc21f) but differ by two distinct sources. No other table row is asserted attained.

## Why the tariff is global

Within any chosen subfamily delete a vertex of short degree at least two until the graph consists of isolates and edges. With t components and k two-vertex components its size is t+k. Each reinstatement increases 3N+X−4m by at least two. The [full rank-38 switch bounds](https://github.com/mxym/math/commit/a50b041aa7a2253bdd49ec5bc718e6e24c953869) say t≤18, k≤1,4,8,12 at t=18,17,16,15 respectively and elsewhere k≤t. Hence 4t+k≤72 except t=18,k=1. This single exception has nineteen physical sources and its only short edge contributes one to X by the theorem. In all cases 3k+X≥4(t+k)−72. Sum over the 4,158 possible root pairs. A genuine 337 is charged once at its own positive pair, and an unordered source pair is never charged at a second pair of roots.

Replay: `python3 -I -B verify.py` (standard library; enumerates seventeen canonical mother charts and all extensions without a numerical solver).
