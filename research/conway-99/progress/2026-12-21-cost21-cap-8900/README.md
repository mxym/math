# Nine reflection pairs excluded and the rank-38 cost-21 cap drops to 8,900

Zhang, Yongxian · December 2026

**Theorem.** A candidate SRG(99,14,1,2) whose Seidel rank modulo seven is 38, 40 or 42 has at most **8,900** positive-charge cost-21 fields in the whole graph. This uses the unconditional same-edge angle-three and angle-four exclusions, together with the prior angle-one/five exclusions, and makes **no** absence assumption about the twelve selected types. It does **not** use an exclusion of mixed-parity angle two. The new tied-component bound below is rank independent, but the 8,900 total is not asserted at rank 36.

Use the established six-bit wing model and [triangular-prism budget](../2026-12-21-rank38-cost21-prism-cap/README.md). A direction pairs two actual positive-charge fields at the same physical edge. After orienting two directions to nonnegative inner product, angle zero forces distance three in the wing code and disjoint dark cycles; angle two permits distance two (disjoint cycles) or three (two overlapping sites). Hence cross-parity words have Hamming distance three and within one parity dark supports are disjoint. Antipodal words are the same projective direction. Changing signs or permuting coordinates preserves projective distances, ranks and the necessary Bessel constraints; a uniform single-coordinate flip can make the chosen larger parity class even.

## No nine directions at one edge

In a family of nine mono-parity words choose the representatives with top bit zero. There are 16 projective words in either parity. For a selected a-subset its within-class Gram matrix G has diagonal 12 and off-diagonal entries 6−2·Hamming, since dark supports are disjoint. Any such Gram has rank at most 44−r≤6 over F7 at the three stated graph ranks. Let W be the a×6 matrix of ±1 wing words. Independently the [physical wing-projector argument](../2026-12-21-cost21-allrank-prism-cap/README.md) gives WᵀW≤15I as real matrices. Indeed for v=Σc_i z_i the wing restriction h has squared norm ||Wᵀc||², while ||v||²=||h||²+6||c||². The projected squared norm of h is (5/7)||h||², and ⟨v,Πh⟩=||h||². Cauchy–Schwarz gives the claimed inequality. At a=9 the diagonal of 15I−WᵀW is 6, so each pair of columns must have absolute inner product at most 6.

Of the 11,440 nine-subsets, the mod-seven ranks 6,7,8,9 occur on 240,960,5760,4480 subsets respectively. All 240 rank-six survivors have two columns of absolute inner product at least 7, contradicting the 2×2 principal minor.

In a mixed family of nine, take the larger parity class of a=5,6,7,8 words. Every partner on the opposite side must be distance three from them all. No a=5,6,7 subset leaves 9−a partners. At a=8 exactly 720 subsets leave at least one; the within-class Gram of **every** one already has rank seven, which is impossible. This did not use the scalar products between the parity classes (only their bit distances). Thus m(e)≤8 at every edge.

## Four common mates already give at most six

Let θ(e) count the mate edges common to the two transferred wing matchings. This also counts prisms for which e is a rung. If θ=4 the other two axes form an alternating four-site component. Fix the word orientation on that component. Then the four remaining single-axis bits lie in Q4; their projected word set is independent since no two words can differ in only one bit. There are precisely sixteen independent seven-subsets of Q4: eight entirely even, eight entirely odd, as the elementary checker confirms. Thus a hypothetical seven directions at θ=4 all have the same six-bit parity, so their dark cycles are pairwise disjoint.

Take the two always-positive X sites in the tied component and the two always-positive Y sites matched across from the two negative X sites there. In each selected direction these four positive sites have one neighbor each among its three negative dark sites. At least one pair has a shared dark neighbor. Across seven directions those witnesses are distinct. But the within-X pair already shares p and the within-Y pair shares q, leaving at most one dark common neighbor per pair. All four X–Y pairs are nonadjacent and have eight common-neighbor slots in total; the two X-mate and two Y-mate paths through the tied four-cycle consume four near-wing slots, leaving at most four dark slots. At most 1+1+4=6 witnesses are available, contrary to seven. This is the existing four-site pigeonhole, now applied at seven instead of eight after the cube classification. Thus θ=4 implies m≤6 at every rank for the permitted angles.

## Sum over the graph

At θ=0,1,2,3 the earlier alternating-component count gives m≤4, θ=5 is impossible, and θ=6 has m≤8 by the nine-word exclusion above. Consequently 3m(e)≤12+2θ(e). As Σ_e θ(e)=3P and **P≤839** at every rank by the [crossing bound](../2026-12-20-crossing-bound-1641/README.md), the desired population is 2Σm(e)≤5544+4P≤8900. Run `python3 verify.py`. All finite checks require only integer arithmetic.



The independent replay reproduced all mono- and mixed-parity counts and the 16 independent cube subsets.
