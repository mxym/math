# Original-coclique prices for 121 and 337

Zhang, Yongxian

Let C₀ count the original seven-class-zero 22-cocliques of the physical graph, V the number of genuine positive-charge unit 121s, and B the number of genuine 337s. At Seidel rank 38, 40, or 42, where each physical edge supports at most six 121 reflection directions, i.e. at most twelve positive-charge fields with their sole positive edge there, one has
```
                       B ≥ (C₀/2) (V−4620)₊ .
```
Here x₊=max(0,x). These are graph-wide totals, not per-extension folded counts. If C₀≥2 there is also the pairwise bound
```
    2(C₀−1)B ≥ Σ_{I<J} [ (V−12(165+10s))₊ + (V−12(605−10s))₊ ],
                        s=|I∩J|.
```
At rank 38 one may use s∈{1,8}. In particular B≥(C₀/4)(V−2940)₊ in addition to the first bound; for V≤6300 the pair bound has an earlier onset. No positive lower bound on C₀ is asserted here.

For a positive edge e let n_e denote the number of genuine 121s having this sole positive edge; Σ n_e=V. By the [physical six-direction bound](2026-12-21-rank38-six-directions/README.md), n_e≤12 in the stated ranks. For any original coclique I, each physical 121 belongs to at least one eligible extension (the standard native probability is 8/p>0); I is eligible in all of them by its original zero class. Its edge reflection stays in that extension. Thus every physical reflection pair applies in the [literal Hoffman-angle identity](../unpublished-neighbor-sieve/shared-norm-18/cost21-hoffman-edge.md): the pair has exactly one 121 with c·1_I=3 iff I meets the edge, otherwise none. The [unconditional global extreme-coclique uniqueness](2026-12-21-337-global-extreme-cocliques.md) shows that every such extreme 121/coclique incidence gives a different physical 337, also across different cocliques. Hence
```
                      2B ≥ Σ_I Σ_{e meets I} n_e .
```
There are 693 edges and 22·14=308 touch a given independent I, so at most 385·12 of the fields can have their edge miss I. This proves the first bound.

For distinct original I,J, the edges that touch both are the 14s incident to I∩J together with the 4(22−s) edges between I∖J and J∖I; each site outside a 22-coclique meets four of its sites. Hence the number touching both is 88+10s, so 605−10s do not touch both. The number missing both is 693−616+(88+10s)=165+10s. An edge that touches at least one is counted once, and those touching both once again. Applying n_e≤12 separately to the two complements gives the two positive parts in the pair formula. Sum over pairs: each single-I hit multiplicity occurs C₀−1 times.

The centered indicators of two original seven-class-zero cocliques have integral seven-pairing, so s≡44/9≡1 mod 7; the coclique distance gap rules out s>15 when distinct. At rank 38 the option s=15 is impossible: the difference would be a norm-14 field of original seven-class zero, excluded by the [original Fano theorem](2026-12-20-rank38-original-fano/README.md). For s≤8, the first positive part in the pair bound is at least (V−2940)₊, giving the simpler uniform estimate. For large V the single bound supersedes that simpler estimate. At ranks admitting s=15, the analogous first-part threshold is 3780 instead.